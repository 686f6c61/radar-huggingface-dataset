# QBANIN/DaisyRose-27B-Heretic-v2-DFlash2-Basalt-Q8_0

## Resumen

DaisyRose-27B-Heretic-v2-DFlash2-Basalt-Q8_0 es un paquete de inferencia (formato `.basalt` v2) publicado por el usuario QBANIN que combina el modelo base RadixArk/DaisyRose-27B-Heretic-v2-MTP con un borrador de bloques DFlash2 (z-lab/Qwen3.8-27B-DFlash2) en lugar del borrador MTP original. El paquete esta cuantizado en Q8_0 para las capas MLP y de atencion, manteniendo cabeza y embeddings en BF16, y ocupa aproximadamente 31 GiB en un unico archivo con 9 secciones.

La relevancia de esta publicacion es de tipo practico: no es un modelo entrenado desde cero, sino un empaquetado listo para usar con decodificacion especulativa por bloques no causal con ventana deslizante, lo que permite acelerar la generacion en motores compatibles con Basalt sin reentrenar nada. El nombre del modelo base (27B) sugiere un transformer denso de unos 27.000 millones de parametros, y el pack incluye soporte de vision mediante `mmproj`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (inferido del nombre del modelo base, 27B); decodificacion especulativa con borrador DFlash2 no causal de ventana deslizante |
| Parametros totales | ~27B (segun el nombre del modelo base; no se detalla el desglose exacto) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (el borrador usa ventana deslizante de 2048 tokens) |
| Tipos de cuantizacion | Q8_0 (MLP y atencion), BF16 (cabeza y embeddings) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.basalt` (Basalt model file, v2); ~31 GiB, 9 secciones |

## Arquitectura y entrenamiento

El modelo base es RadixArk/DaisyRose-27B-Heretic-v2-MTP, un modelo de unos 27B parametros con cabeza de prediccion multi-token (MTP). Sobre el se ha sustituido el borrador MTP por el DFlash2 de z-lab/Qwen3.8-27B-DFlash2, un borrador de bloques no causal con ventana deslizante de 2048 tokens que opera sobre las capas objetivo [5, 19, 33, 47, 61] del modelo principal. El motor de inferencia Basalt prioriza DFlash2 sobre la capa MTP cuando ambos estan presentes.

No se dispone de informacion sobre los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni sobre innovaciones adicionales aparte de la decodificacion especulativa por bloques. El pack incluye el proyector multimodal `mmproj` para vision.

## Capacidades

- Generacion de texto autoregresiva con decodificacion especulativa acelerada mediante el borrador DFlash2.
- Capacidades de vision, al incluirse el archivo `mmproj` en el pack.
- Razonamiento y generacion de codigo: no disponible (no se documentan capacidades especificas en la model card).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo de razonamiento con etiquetas think: no disponible.

## Casos de uso

- Inferencia local acelerada en motores Basalt: el pack esta disenado para cargarse directamente en el motor Basalt, que usara el borrador DFlash2 para generar varios tokens por paso de verificacion, reduciendo la latencia frente a la decodificacion autoregresiva pura.
- Despliegue de un modelo de 27B en cuantizacion Q8_0: al mantener MLP y atencion en Q8_0 y solo cabeza y embeddings en BF16, se logra un equilibrio entre calidad numerica y huella de memoria (~31 GiB), util en servidores con una o dos GPU de gama alta.
- Aplicaciones multimodales con imagen: la inclusion del `mmproj` permite usar el modelo para tareas de vision-lenguaje (descripcion de imagenes, preguntas sobre imagenes) en entornos donde se requiera un modelo de ~27B con licencia MIT.
- Experimentacion con decodificacion especulativa: investigadores pueden comparar el rendimiento del borrador DFlash2 frente al MTP original sobre el mismo modelo base, evaluando tasas de aceptacion y throughput.
- Prototipado de asistentes conversacionales: la licencia MIT y el formato de archivo unico facilitan integrar el modelo en proyectos propios sin restricciones comerciales.
- Evaluacion comparativa de cuantizaciones: al ser un Q8_0 documentado con SHA-256, sirve como referencia reproducible para medir degradacion de calidad frente a BF16 en el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~31 GiB solo para los pesos del archivo `.basalt`; hay que sumar la memoria del contexto KV y del borrador DFlash2, por lo que se recomienda al menos 40-48 GB de VRAM en total.
- GPU recomendadas: A100 80GB, H100 80GB o configuraciones multi-GPU (por ejemplo, 2x RTX 4090 de 24 GB) para cargar el modelo completo.
- Cabe en consumer GPU: no en una unica GPU de consumo de 24 GB; si en configuraciones con dos o mas RTX 4090/5090 o en GPUs de estacion de trabajo con 48 GB o mas.
- Opciones de despliegue: motor Basalt (formato `.basalt` v2); no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible; la decodificacion especulativa con DFlash2 deberia reducir la latencia frente a la decodificacion estandar, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DaisyRose-27B-Heretic-v2-DFlash2-Basalt-Q8_0 | ~27B | no disponible | MIT | `.basalt` v2 | Borrador DFlash2, Q8_0, incluye mmproj |
| RadixArk/DaisyRose-27B-Heretic-v2-MTP | ~27B | no disponible | no disponible | no disponible | Modelo base con borrador MTP original |
| z-lab/Qwen3.8-27B-DFlash2 | no disponible | no disponible | no disponible | no disponible | Solo el borrador DFlash2, no el modelo completo |

No se dispone de datos de rendimiento ni de contexto para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- La model card no documenta sesgos, idiomas soportados ni comportamiento en dominios sensibles.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un modelo de 27B cuantizado en Q8_0, cabe esperar el comportamiento tipico de los LLM, pero no hay datos.
- La cuantizacion Q8_0 en MLP y atencion puede introducir una degradacion menor de calidad frente a BF16; no se aportan mediciones.
- El formato `.basalt` v2 es especifico del motor Basalt, lo que limita la portabilidad a otros motores de inferencia.
- La licencia MIT permite uso comercial, pero el modelo base y el borrador DFlash2 pueden tener condiciones propias no reflejadas en esta ficha; conviene verificar las licencias de RadixArk/DaisyRose-27B-Heretic-v2-MTP y de z-lab/Qwen3.8-27B-DFlash2 antes de produccion.
- El repositorio tiene muy pocas descargas (28) y ningun like, y fue creado en diciembre de 2026; se trata de una publicacion reciente y poco validada por la comunidad.
- No se documenta la longitud de contexto real del modelo base, dato critico para planificar aplicaciones de contexto largo.

## Enlaces

- Hugging Face: https://huggingface.co/QBANIN/DaisyRose-27B-Heretic-v2-DFlash2-Basalt-Q8_0
- Modelo base: https://huggingface.co/RadixArk/DaisyRose-27B-Heretic-v2-MTP
- Borrador DFlash2: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
