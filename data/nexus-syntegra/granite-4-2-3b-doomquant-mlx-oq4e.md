# nexus-syntegra/Granite-4.2-3B-DoomQuant-MLX-oQ4e

## Resumen

Granite-4.2-3B-DoomQuant-MLX-oQ4e es una cuantización de 5 bits en promedio del modelo base ibm-granite/granite-4.2-3b, publicada por el usuario nexus-syntegra bajo el método propietario DoomQuant y en formato MLX, el runtime de Apple Silicon. El modelo original pertenece a IBM y la versión cuantizada conserva la misma licencia Apache 2.0 y los 131.072 tokens de ventana de contexto del original.

La relevancia de esta ficha radica en que reduce el peso en disco del modelo original de 7,32 GB a 2,29 GB (un 69% menos) manteniendo, según las mediciones del autor, la misma siguiente palabra en el 95,0% de los casos sobre un conjunto de evaluación de 274.050 tokens no vistos durante la cuantización. Está pensado exclusivamente para Macs con chip Apple M1 o superior y se ejecuta con mlx-lm o LM Studio sin dependencias adicionales.

El modelo base tiene 3.659.737.600 parámetros y soporta 12 idiomas (en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh), lo que lo convierte en una opción razonable para desarrollo local en portátiles Apple con memoria unificada limitada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Granite 4.2; esta ficha no detalla la arquitectura del original) |
| Parámetros totales | 3.659.737.600 |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantización | 5 bits por parámetro en promedio (método DoomQuant; familia oQ3e, oQ3.5e, oQ4e, oQ5e, oQ6e) |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Granite 4.2 3B ni su proceso de entrenamiento. Se conoce únicamente que el modelo original ocupa 7,32 GB en disco con 16 bits por parámetro, que emplea 3.659.737.600 parámetros y que soporta una ventana de contexto de 131.072 tokens.

Sobre la cuantización, el autor aplica su método DoomQuant, que parte de un enfoque orientado a preservar primero la calidad, después la velocidad y por último el tamaño. La versión oQ4e ocupa 2,29 GB, reduce el peso un 69% respecto al original y, según la medición del autor sobre 274.050 tokens no vistos, reproduce la misma siguiente palabra en el 95,0% de los casos. La métrica propietaria "drift" asigna 44,7 a esta versión frente a 0 del original. El autor afirma que esta variante es más fiel al original que 11 de los 14 archivos MLX publicados que probó, mientras que 3 le superan.

No hay información disponible sobre composición del dataset, número de tokens de entrenamiento, RLHF, DPO ni innovaciones técnicas del modelo base.

## Capacidades

- Generación de texto y modo conversacional (pipeline `text-generation`, tag `conversational`).
- Soporte multilingüe en 12 idiomas: inglés, alemán, español, francés, japonés, portugués, árabe, checo, italiano, coreano, neerlandés y chino.
- Contexto largo de 131.072 tokens.
- Compatible con mlx-lm (`mlx_lm.chat`, `mlx_lm.server`) y LM Studio, incluido servicio con API compatible con OpenAI en `http://localhost:8080`.
- Capacidades de tool calling, agentes, visión, audio o modo de razonamiento con etiquetas think: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional local en un Mac: el modelo puede cargarse con `mlx_lm.chat` y mantener conversaciones multi-turno aprovechando su ventana de 131.072 tokens, sin enviar datos a servicios externos.
- Procesamiento de documentos extensos en local: la ventana de 131.072 tokens permite introducir contratos, informes o bases de código medianas completas para resumen, extracción o preguntas y respuestas.
- Desarrollo de aplicaciones en Mac: `mlx_lm.server` expone una API compatible con OpenAI, por lo que el modelo puede integrarse en un backend local de pruebas sin reescribir el cliente.
- Prototipado multilingüe: los 12 idiomas soportados permiten generar y traducir contenido en mercados europeos y asiáticos durante la fase de desarrollo.
- Generación asistida en portátiles con memoria unificada limitada: el archivo de 2,29 GB cabe con holgura en Macs con 8 o 16 GB de memoria unificada, donde el modelo original de 7,32 GB resulta inviable en configuraciones básicas.
- Evaluación comparativa de cuantizaciones: el autor publica cinco versiones del mismo modelo (oQ3e a oQ6e) con drift y porcentaje de palabras cambiadas, lo que permite elegir el compromiso tamaño-fidelidad para cada aplicación.
- Servicio local con LM Studio: el formato MLX es cargable directamente en LM Studio, útil para equipos que prefieren interfaz gráfica sobre línea de comandos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K u otros). El autor solo reporta métricas internas de cuantización frente al modelo original.

| Métrica (autor) | oQ4e | Original |
|---|---:|---:|
| Descarga | 2,29 GB | 7,32 GB |
| Misma siguiente palabra (de 100) | 95,0 | 100 |
| Drift (menor es mejor) | 44,7 | 0 |
| Bits por parámetro (promedio) | 5,00 | 16 |
| Contexto (tokens) | 131.072 | 131.072 |

Comparativa entre variantes de la misma familia:

| Versión | Descarga | Palabras cambiadas (de 100) | Drift |
|---|---:|---:|---:|
| oQ3e | 1,60 GB | 13,3 | 206,2 |
| oQ3.5e | 1,94 GB | 7,9 | 90,3 |
| oQ4e | 2,29 GB | 5,0 | 44,7 |
| oQ5e | 2,63 GB | 3,4 | 25,5 |
| oQ6e | 2,97 GB | 2,3 | 15,4 |
| Original | 7,32 GB | 0 | 0 |

## Requisitos de hardware

- VRAM o memoria unificada estimada: el repo ocupa 2,3 GB en disco; el requisito exacto de memoria en ejecución no está indicado en la información disponible. Como referencia, el formato es exclusivo de Apple Silicon y el archivo resultante es de 2,29 GB.
- GPU compatibles: Macs con chip Apple M1 o superior. No es ejecutable en GPU NVIDIA, AMD o Intel (para esas plataformas el autor publica variantes GGUF y vLLM W4A16).
- Cabida en GPU de consumo: sí, en Apple Silicon con memoria unificada; no se indica el mínimo concreto de RAM.
- Opciones de despliegue: mlx-lm (chat y servidor con API compatible con OpenAI), LM Studio. Probado con mlx-lm 0.32.3.dev0+bd0c171; versiones anteriores pueden no reconocer el modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Granite-4.2-3B-DoomQuant-MLX-oQ4e | 3.659.737.600 | 131.072 | MLX (safetensors, 5 bits) | Apache 2.0 | 2,29 GB; drift 44,7 |
| Granite-4.2-3B-DoomQuant-MLX-oQ6e | 3.659.737.600 | 131.072 | MLX (safetensors) | Apache 2.0 | 2,97 GB; drift 15,4 |
| Granite-4.2-3B-DoomQuant-MLX-oQ3e | 3.659.737.600 | 131.072 | MLX (safetensors) | Apache 2.0 | 1,60 GB; drift 206,2 |
| ibm-granite/granite-4.2-3b (original) | 3.659.737.600 | 131.072 | Original | Apache 2.0 | 7,32 GB; referencia de calidad |

No se dispone de datos de modelos equivalentes de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Exclusivo de Apple Silicon: requiere un Mac con chip M1 o superior; no se ejecuta en GPUs NVIDIA, AMD ni Intel. Para esas plataformas existen las variantes GGUF y vLLM del mismo autor.
- Pérdida de fidelidad medible: el 5,0% de las palabras cambian respecto al original con un drift de 44,7; en tareas sensibles a precisión puede preferirse oQ5e u oQ6e.
- Compatibilidad de versión: probado con mlx-lm 0.32.3.dev0+bd0c171; versiones anteriores pueden no cargar el modelo.
- Riesgo de alucinación: no se reportan evaluaciones de veracidad ni de sesgos en la información disponible.
- Cuantización de terceros: el método DoomQuant y las métricas de drift son propietarios y no han sido verificados de forma independiente.
- Los nombres "oQ4e" y similares designan el tamaño, pero las versiones se generaron con DoomQuant, no con la herramienta oQ estándar.
- Restricciones de licencia: Apache 2.0, sin restricciones conocidas para uso comercial, siempre que se respete la atribución del modelo original de IBM.
- El recuento de parámetros figura como no verificado en los metadatos de Hugging Face.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: adopción muy limitada y sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nexus-syntegra/Granite-4.2-3B-DoomQuant-MLX-oQ4e
- Modelo base: ibm-granite/granite-4.2-3b (referenciado en los metadatos)
- Variante oQ3e: https://huggingface.co/nexus-syntegra/Granite-4.2-3B-DoomQuant-MLX-oQ3e
- Variante oQ3.5e: https://huggingface.co/nexus-syntegra/Granite-4.2-3B-DoomQuant-MLX-oQ3.5e
- Variante oQ5e: https://huggingface.co/nexus-syntegra/Granite-4.2-3B-DoomQuant-MLX-oQ5e
- Variante oQ6e: https://huggingface.co/nexus-syntegra/Granite-4.2-3B-DoomQuant-MLX-oQ6e
- Variante GGUF: https://huggingface.co/nexus-syntegra/Granite-4.2-3B-DoomQuant-GGUF
- Variante vLLM W4A16: https://huggingface.co/nexus-syntegra/Granite-4.2-3B-DoomQuant-W4A16
- Variante vLLM W4A16-L: https://huggingface.co/nexus-syntegra/Granite-4.2-3B-DoomQuant-W4A16-L
