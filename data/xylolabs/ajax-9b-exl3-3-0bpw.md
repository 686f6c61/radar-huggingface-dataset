# Xylolabs/Ajax-9B-EXL3-3.0bpw

## Resumen
Ajax-9B-EXL3-3.0bpw es una cuantización de 3 bits en formato EXL3 (exllamav3) del modelo base pewdsiepie/Ajax-9B, publicada por Xylolabs. El modelo original es un transformer de aproximadamente 9.000 millones de parámetros (según el nombre del checkpoint) orientado a generación de texto y conversación, y esta versión comprimida busca reducir la huella de memoria y el coste de inferencia para poder ejecutarlo en GPUs de gama alta de consumo o en servidores con VRAM limitada.

La ficha se publica el 1 de enero de 2027 y el repositorio ocupa 6,5 GB en safetensors para EXL3. El acceso está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos. No se han publicado datos de benchmarks, composición del dataset ni idiomas soportados en la información disponible del repositorio.

Es relevante ahora porque EXL3 con 3,0 bpw permite servir un modelo de 9B con una huella de pesos muy inferior a la de una cuantización de 4 bits convencional, y porque la librería exllamav3 está orientada a inferencia rápida con kernels optimizados en GPUs NVIDIA recientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiqueta `qwen3_5` en el repo; detalle de arquitectura no disponible) |
| Parametros totales | Aproximadamente 9.000 millones (según el nombre del modelo; recuento sin verificar) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3, 3 bits, 3,0 bpw |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (EXL3, librería exllamav3) |

## Arquitectura y entrenamiento
La información disponible no describe la arquitectura interna del modelo base más allá de la etiqueta `qwen3_5`, que sugiere una familia derivada de Qwen 3.5, y de la etiqueta `exllamav3`, que identifica el runtime de cuantización. Se trata, por tanto, de un transformer de aproximadamente 9B parámetros cuantizado a 3 bits mediante la técnica EXL3 de ExLlamaV3. EXL3 utiliza cuantización de bloques con escalas y offsets y kernels escritos específicamente para GPUs NVIDIA, con el objetivo de mantener la calidad cerca de la del modelo original mientras reduce el tamaño de los pesos a unos 3 bits por parámetro.

No se dispone de datos sobre el número de tokens de entrenamiento del modelo base, la composición del dataset, ni si hubo etapas de RLHF, DPO o supervisión adicional. Tampoco se documenta ninguna innovación técnica adicional en el repositorio de esta cuantización.

## Capacidades
- Generación de texto y conversación multi-turno (el pipeline declarado es text-generation y el tag `conversational`).
- Compatible con el runtime exllamav3, lo que permite decodificación con kernels CUDA optimizados.
- Cuantización de 3 bits con 3,0 bpw, pensada para reducir VPRA por ampliar la ventana de contexto en memoria.
- No se documentan capacidades específicas de razonamiento, código, matemáticas, visión o tool calling en la información disponible.
- No se documenta soporte multilingüe ni lista de idiomas.
- No se indica soporte de agentes ni de modos de razonamiento explícitos.

## Casos de uso
- Despliegue en GPU de consumo: al comprimir un modelo de 9B a 3,0 bpw, los pesos ocupan del orden de 3,4 GB, lo que permite cargarlo en tarjetas de 8-12 GB con margen para la caché KV y atender conversaciones en local.
- Chat conversacional en producción: el modelo está etiquetado como `conversational`, por lo que puede integrarse en una API de atención al cliente con historial de conversación, siempre que se ajuste la longitud de contexto del modelo base y se valide la calidad tras cuantizar.
- Servidores de inferencia con exllamav3: ExLlamaV3 ofrece kernels CUDA y soporte de batching, lo que lo hace adecuado para servir el modelo detrás de una API REST o gRPC en entornos con GPUs RTX 4090, RTX 5090 o A100.
- Prototipado e investigación: el tamaño reducido permite iterar sobre prompts y evaluaciones en un solo equipo sin necesidad de un clúster, más adecuado para pruebas que para producción a gran escala.
- Ejecución en entornos con restricciones de memoria: útil en máquinas con una única GPU de gama media donde un modelo de 9B en FP16 (unos 18 GB) no cabría.
- Experimentación con cuantización de 3 bits: sirve para comparar pérdida de calidad y rendimiento de EXL3 frente a otras cuantizaciones del mismo modelo base (GGUF, AWQ, GPTQ) en tareas de evaluación propias.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: del orden de 3,4-4 GB para los pesos cuantizados (6,5 GB en repo según el tamaño reportado, incluyendo metadatos y archivos auxiliares) más caché KV; no se dispone de cifras oficiales.
- GPUs recomendadas: NVIDIA con soporte CUDA para exllamav3; se citan RTX 4090, RTX 5090 y A100/H100 como habituales para este runtime, aunque no hay recomendaciones oficiales del autor.
- Cabe en GPU de consumo: previsiblemente en tarjetas de 8 GB o más si se limita la longitud de contexto, pero no se documenta oficialmente.
- Opciones de despliegue: exllamav3 es el runtime principal; no se ha publicado versión GGUF para llama.cpp u Ollama, ni configuración para vLLM o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No disponible.

## Limitaciones y advertencias
- Alucinación: la cuantización a 3 bits puede aumentar la tasa de errores factuales frente al modelo base; no hay evaluaciones publicadas que lo confirmen.
- Calidad tras cuantizar: no se aportan métricas de degradación de calidad respecto del modelo pewdsiepie/Ajax-9B original.
- Idiomas: no se especifican los idiomas soportados; no se puede garantizar el rendimiento en castellano.
- Contexto: la longitud de contexto del modelo base no se indica en el repositorio.
- Acceso: el repositorio está restringido (gated) y requiere aceptar condiciones en Hugging Face antes de descargar los pesos.
- Licencia: Apache-2.0 permite uso comercial y modificación, pero conviene revisar también la licencia y condiciones del modelo base pewdsiepie/Ajax-9B (no constan en esta ficha).
- Compatibilidad: el formato EXL3 requiere exllamav3, por lo que no es directamente ejecutable en stacks estándar de llama.cpp, Ollama o vLLM sin herramientas adicionales.
- Datos sin verificar: el tamaño de 9B procede del nombre del modelo y el recuento de parámetros no está verificado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Ajax-9B-EXL3-3.0bpw
- Modelo base: https://huggingface.co/pewdsiepie/Ajax-9B
- Librería exllamav3: https://github.com/turboderp-org/exllamav3
