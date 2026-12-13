# WWRJ-2025/Omega-Evolution-9B-v2.2-Q4_0-GGUF

## Resumen

Omega-Evolution-9B-v2.2-Q4_0-GGUF es una recuantizacion en formato GGUF del modelo ReadyArt/Omega-Evolution-9B-v2.2, un finetune orientado a roleplay y contenido NSFW. El modelo original parte de una arquitectura hibrida SSM + atencion (identificada como `qwen35` en los metadatos) con 32 capas y una ventana de contexto declarada de 262.144 tokens. Esta version concreta ha sido publicada por el usuario WWRJ-2025 con el objetivo explicito de reducir el peso del archivo para permitir su ejecucion en dispositivos moviles.

El problema que resuelve esta ficha es de empaquetado: la release GGUF original mantiene atencion y SSM en Q8 y los embeddings y la cabeza de salida en BF16, de modo que incluso su archivo etiquetado como "Q4" pesa 9,23 GB. Esta recuantizacion aplica Q4_0 a todos los pesos 2D, incluidos embedding y output head, conservando normas y `ssm_conv1d` en F32, y reduce el archivo a 5,05 GB.

Es relevante ahora por su caracter practico: demuestra el coste real en calidad de forzar una cuantizacion agresiva sobre un finetune de roleplay para llevarlo a hardware de gama movil. No aporta innovacion arquitectonica ni de entrenamiento; su interes es operativo y de despliegue en el extremo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen35` hibrida SSM + atencion, 32 capas |
| Parametros totales | no disponible (el nombre indica 9B; no confirmado en la informacion) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (segun metadatos) |
| Tipos de cuantizacion | Q4_0 (pesos 2D); F32 en normas y `ssm_conv1d`; proyector de vision BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura declarada en los metadatos es `qwen35`, descrita como hibrida de SSM y atencion con 32 capas. No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el finetune original empleo RLHF, DPO u otra tecnica de alineacion. El vocabulario es de 248.320 entradas.

La innovacion tecnica de esta release es puramente de cuantizacion: se parte del archivo fuente hibrido Q8 del autor original y se recuantiza a Q4_0 cada peso bidimensional, incluidos el token embedding y la cabeza de salida, manteniendo en F32 las normas y la convolucion del SSM. El autor declara verificacion estructural y numerica (histograma de tensores, metadatos y correlacion de dequantizacion de 0,995 frente al origen), pero no realizo ninguna prueba de ejecucion antes de la subida. Se incluye ademas el proyector de vision `mmproj` en BF16 procedente de la release original.

## Capacidades

- Generacion de texto orientada a roleplay y conversacion creativa, segun la especializacion declarada del finetune.
- Capacidad de vision potencial: se distribuye un proyector multimodal `mmproj` en BF16, aunque no se documenta su funcionamiento en esta release.
- Ventana de contexto muy amplia (262.144 tokens segun metadatos), adecuada para dialogos largos o narrativa extensa.
- Soporte de tool calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible en la informacion.
- Modo thinking, audio u otras capacidades especiales: no disponible en la informacion.

## Casos de uso

- Roleplay conversacional en dispositivo movil: el archivo de 5,05 GB permite ejecutar el modelo en telefonos de gama alta con suficiente RAM, manteniendo el caracter de finetune de rol gracias a la ventana de contexto declarada.
- Prototipado offline sin conectividad: al ser un GGUF autocontenido, puede desplegarse en entornos sin red para pruebas de generacion creativa o narrativa interactiva.
- Evaluacion comparativa de cuantizaciones: sirve para medir la perdida de calidad de Q4_0 frente al Q8 hibrido original en tareas de roleplay, util para decidir el compromiso tamano/calidad en produccion.
- Generacion de ficcion interactiva de formato largo: los 262.144 tokens de contexto permiten mantener arcos narrativos extensos sin truncar el historial.
- Despliegue en hardware de bajos recursos: con llama.cpp u Ollama en equipos con 8 GB de RAM, permite experimentar con un modelo de ~9B sin GPU dedicada.
- Pruebas de integracion multimodal: el proyector `mmproj` en BF16 permite evaluar el pipeline de vision del modelo original en el mismo entorno GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta una correlacion de dequantizacion de 0,995 frente al archivo fuente, que es una metrica de fidelidad de cuantizacion y no de calidad de tarea.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el archivo GGUF pesa 5,05 GB; se recomienda al menos 6-8 GB de memoria disponible para cargar pesos y contexto.
- GPU recomendadas: no especificadas en la informacion; por tamano, cabria en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 y GPUs de datacenter como A100 o H100.
- Cabe en GPU de consumo: si, en cualquier GPU con 8 GB o mas de VRAM; tambien en CPU con RAM suficiente.
- Opciones de despliegue: llama.cpp, Ollama y otros runtimes compatibles con GGUF; el proyector de vision requiere un runtime que soporte `mmproj` (por ejemplo, llama.cpp con soporte multimodal).
- Latencia y throughput: no disponibles; el autor no realizo prueba de ejecucion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Omega-Evolution-9B-v2.2 Q4_0 (esta ficha) | ~9B (segun nombre) | 262.144 | Q4_0, 5,05 GB | Apache-2.0 | Hugging Face |
| ReadyArt/Omega-Evolution-9B-v2.2-GGUF (original) | ~9B (segun nombre) | 262.144 | Q8 hibrido, 9,23 GB | Apache-2.0 | Hugging Face |
| ReadyArt/Omega-Evolution-9B-v2.2 (base) | ~9B (segun nombre) | 262.144 | pesos completos | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento para establecer comparaciones cuantitativas con otras familias de modelos de tamano similar.

## Limitaciones y advertencias

- Perdida de calidad: el propio autor advierte que Q4_0 pierde mas calidad que Q4_K_M, especialmente en finetunes de roleplay; si hay RAM suficiente, recomienda los archivos de mayor precision.
- Sin prueba de ejecucion: la verificacion fue solo estructural y numerica; no se realizo un smoke test en runtime, por lo que pueden aparecer fallos de comportamiento.
- Contenido NSFW y "unaligned": es un finetune de roleplay no alineado; requiere uso responsable y solo donde sea legal.
- Sesgos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no cuantificado; inherente a modelos de este tipo y agravado por la cuantizacion agresiva.
- Idiomas: no se especifican los idiomas soportados.
- Licencia: Apache-2.0 permite uso comercial, pero el contenido NSFW del finetune puede limitar su despliegue en productos publicos.
- Contexto: los 262.144 tokens figuran en metadatos; no se confirma su eficacia real tras la recuantizacion ni el consumo de memoria asociado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WWRJ-2025/Omega-Evolution-9B-v2.2-Q4_0-GGUF
- Modelo base: https://huggingface.co/ReadyArt/Omega-Evolution-9B-v2.2
- GGUF original: https://huggingface.co/ReadyArt/Omega-Evolution-9B-v2.2-GGUF
