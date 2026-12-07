# ntc-ai/model-glue-sd15-sana-text

## Resumen

model-glue-sd15-sana-text es un conjunto de tres puentes (bridges) entrenados que traducen los estados contextuales de texto del codificador CLIP de Stable Diffusion 1.5 (77 × 768) a los estados de condicionamiento nativos de SANA (77 × 2304) más una máscara de validez. Lo desarrolla el usuario ntc-ai dentro del proyecto Model Glue. No es un modelo generativo autónomo: es un adaptador que permite reutilizar prompts y embeddings de SD1.5 como entrada para el transformer de SANA, evitando depender del codificador Gemma que SANA usa por defecto.

El checkpoint por defecto contiene 7.182.917 parámetros y se ejecuta como un forward determinista de una sola pasada, seguido del muestreo estándar de SANA con el transformer y el decodificador DC-AE congelados. La relevancia actual está en el campo del model stitching: demuestra que es posible transferir la semántica de un codificador de texto a otro sin reentrenar el modelo destino, con un objetivo de pérdida que alinea las predicciones del estudiante y del profesor sobre el mismo latente y timestep.

El repositorio incluye tres variantes con distintos compromisos de máscara y arquitectura de salida, todas con licencia MIT pero con una dependencia crítica: la implementación necesaria para ejecutar los pesos vive en un repositorio privado de GitHub, por lo que los pesos públicos no son utilizables de forma autónoma sin acceso a dicho repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bridge transformer con cross-attention (4 bloques de ancho 384) sobre estados CLIP de SD1.5, con router de mezcla y cabeza de máscara |
| Parametros totales | 7.182.917 (checkpoint por defecto); 15.150.149 (variante expanded-source) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 77 tokens (estados CLIP de SD1.5) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 0,1 GB) |

## Arquitectura y entrenamiento

El puente recibe 77 × 768 estados contextuales de CLIP de SD1.5. Una LayerNorm y una capa lineal 768 → 384 generan las características fuente. La fuente con mean-pooling pasa por un router 768 → 64 → 4 con activación SiLU; una softmax sobre una nube de partículas guardada de 256 × 4 produce una mezcla determinista de cuatro dimensiones que desplaza 77 queries aprendidas. Cuatro bloques de ancho 384 aplican cross-attention de seis cabezas sobre la fuente, seguidas de una feed-forward 384 → 1152 → 384 con GELU, conexiones residuales y LayerNorm. Una cabeza lineal final 384 → 2304 produce el condicionamiento normalizado, reescalado con estadísticas objetivo guardadas; una cabeza lineal separada 384 → 1 predice los logits de máscara. El primer slot BOS siempre se conserva.

El entrenamiento de la continuación ganadora actualiza solo los 887.040 parámetros de proyección de salida que reciben gradientes no nulos; el stem, el router, la nube y los valores de máscara permanecen congelados. La pérdida combina un término de embedding (0,1 × error cuadrático sobre tokens válidos del profesor, normalizado por la varianza por canal) con un término que iguala las predicciones de SANA congelado usando condicionamiento estudiante y nativo positivo/vacío en el mismo latente y timestep, incluyendo una predicción guiada con escala 4,5. Se usa Adam con LR inicial 1e-5, betas (0,0; 0,999), decaimiento coseno retardado, clipping de gradiente a 1,0 y EMA 0,98. Cada actualización usa 32 filas de embedding y cuatro ejemplos funcionales. La selección se hace por LPIPS renderizado en validación. Las pérdidas GAN, de partículas, de máscara BCE y de rollout completo están inactivas en esta continuación ganadora.

## Capacidades

- Traducción de estados de texto: convierte condicionamiento CLIP de SD1.5 en condicionamiento nativo de SANA de 2304 dimensiones.
- Predicción de máscara de validez por token, con umbral a cero y sesgo de máscara calibrado (resta de 2,0417721271514893).
- Forward determinista de una sola pasada, sin muestreo de partículas ni selección de candidatos en inferencia.
- Compatible con el flujo de muestreo estándar de SANA una vez generado el condicionamiento.
- No requiere el codificador Gemma en despliegue: el condicionamiento vacío nativo de SANA está almacenado en cada checkpoint.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- Sin capacidades de visión, audio ni modo thinking.
- Multilingüe limitado al inglés, heredado del codificador CLIP de SD1.5.

## Casos de uso

- Reutilización de prompts existentes de SD1.5 en pipelines SANA: equipos con bibliotecas de prompts y embeddings CLIP ya validados pueden alimentar SANA sin reescribir la capa de texto, gracias a la traducción directa de los 77 × 768 estados.
- Migración incremental de infraestructura de generación: permite mantener el codificador CLIP en producción mientras se evalúa SANA como generador, reduciendo el coste de un cambio completo de stack.
- Investigación en model stitching: sirve como caso de estudio reproducible de transferencia de representaciones entre codificadores de texto con objetivos de alineación funcional sobre latentes.
- Evaluación comparativa de codificadores de texto para difusión: al aislar la traducción de estados, permite medir cuánto de la calidad de SANA depende de su condicionamiento nativo frente al de SD1.5.
- Prototipado de control condicional sobre SANA: la máscara por token predicha por el puente puede usarse para enmascarar tokens no válidos en flujos de condicionamiento parcial.
- Docencia y divulgación técnica: la formulación completa con diagrama, recuentos de parámetros y controles de entrenamiento publicada en el repositorio facilita explicar arquitecturas de puentes y calibración de máscaras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona selección por LPIPS renderizado en validación y una comparación de ranking de validación combinado entre las tres variantes, pero no se aportan cifras numéricas de LPIPS, CLIP score ni FID.

## Requisitos de hardware

- VRAM estimada para el puente: inferior a 1 GB en fp32 (7,2 M de parámetros, repo de 0,1 GB); la variante expanded-source ronda los 60 MB de pesos.
- El coste real de VRAM lo determina el transformer SANA 600M y el decodificador DC-AE, no el puente.
- GPU recomendadas: cualquier GPU consumer con al menos 8 GB permite ejecutar SANA 600M a 512 px; el puente añade una sobrecarga despreciable.
- Cabe en GPU consumer: sí, incluidas RTX 3060, RTX 4060 y superiores, sujeto a los requisitos de SANA.
- Opciones de despliegue: la model card solo documenta ejecución mediante la implementación de Model Glue (repositorio privado de GitHub, revisión f67054d329fe5246510a094dd791d485526e3dd6) con PyTorch. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un pipeline text-to-image de este tipo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| model-glue-sd15-sana-text | 7,2 M (puente) | 77 tokens | Traduccion CLIP SD1.5 → SANA | MIT | Pesos publicos, codigo privado |
| model-glue-sd15-sana-text (expanded-source) | 15,2 M (puente) | 77 tokens | Igual, con cabeza expandida | MIT | Pesos publicos, codigo privado |
| SANA 600M 512px | ~600 M | 77 tokens (Gemma) | Text-to-image completo | no disponible en la informacion | Publico en Hugging Face |
| Stable Diffusion 1.5 | ~860 M (U-Net) | 77 tokens (CLIP) | Text-to-image completo | CreativeML OpenRAIL-M | Publico |

La comparación directa con otros puentes de model stitching no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Dependencia de código privado: ejecutar los pesos requiere acceso de lectura al repositorio privado 255BITS/model-glue; los pesos públicos no son autónomos.
- El checkpoint transfiere estados de texto CLIP, no el estilo ni la composición generada por SD1.5; la model card lo advierte explícitamente.
- Solo inglés, heredado del codificador CLIP de SD1.5.
- Ventana de contexto fija de 77 tokens, sin posibilidad de prompts más largos.
- Riesgo de alucinación visual y artefactos propios de SANA 600M a 512 px, no mitigado por el puente.
- La calibración de máscara es un ajuste fijo (resta de 2,0417721271514893 al sesgo) validado en un conjunto concreto; puede no generalizar a distribuciones de prompts distintas.
- La variante expanded-source corrige un espacio ciego verificado en la proyección fuente antigua, pero no ganó el ranking de validación combinado; su uso implica un compromiso no cuantificado en la información disponible.
- Licencia MIT en los pesos, pero la licencia del modelo base SANA y del codificador CLIP de SD1.5 debe verificarse por separado para uso comercial.
- Sin benchmarks publicados: no hay evidencia numérica de calidad frente a usar el condicionamiento nativo de SANA.
- El repositorio tiene 56 descargas y 0 likes, sin validación comunitaria significativa.

## Enlaces

- Hugging Face: https://huggingface.co/ntc-ai/model-glue-sd15-sana-text
- Checkpoint por defecto: https://huggingface.co/ntc-ai/model-glue-sd15-sana-text/resolve/main/model.safetensors
- Alternativa linear-uncalibrated: https://huggingface.co/ntc-ai/model-glue-sd15-sana-text/resolve/main/alternatives/linear-uncalibrated.safetensors
- Alternativa expanded-source: https://huggingface.co/ntc-ai/model-glue-sd15-sana-text/resolve/main/alternatives/expanded-source.safetensors
- Formulación completa: https://huggingface.co/ntc-ai/model-glue-sd15-sana-text/blob/main/FORMULATION.md
- Implementación Model Glue (privada): https://github.com/255BITS/model-glue
- Modelo base SANA: https://huggingface.co/Efficient-Large-Model/Sana_600M_512px_diffusers
- Modelo base SD1.5: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
