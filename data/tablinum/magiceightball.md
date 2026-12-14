# tablinum/MagicEightBall

## Resumen

MagicEightBall es un modelo de decisión determinista publicado por el usuario tablinum en Hugging Face. No es un modelo de lenguaje generativo: es un motor de reglas extremadamente compacto que recibe hasta 131.072 tokens de entrada (denominados "Needle 3 tokens"), extrae evidencia y devuelve una respuesta booleana (`may_route`), una categoría (`category`) y una acción propuesta (`action`). Su artefacto nativo ocupa 480 bytes y se ejecuta sobre el Intel Neural Compute Stick original (Myriad 2) mediante OpenVINO 2020.3.2.

El modelo está pensado para escenarios de enrutamiento y clasificación de soporte con contexto muy largo, donde el host se encarga de contar tokens y extraer la evidencia, mientras que el dispositivo ejecuta únicamente la cabeza de decisión. La relevancia radica en su huella mínima (480 bytes en la build nativa, 512 bytes en la build estándar, 192 bytes en la variante ONNX y 1.024 bytes en GGUF) y en su capacidad de procesar documentos de 131.072 tokens con latencias de decenas de milisegundos en hardware de borde de 2017.

El repositorio tiene 0 descargas y 0 likes, un tamaño de 0,0 GB y fue creado el 21 de noviembre de 2026. La licencia indicada es "mit-and-apache-2.0" (etiquetada como `license:other` en la model card). El idioma declarado es inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza de decisión sobre motor de reglas con extracción de evidencia en el host; despliegue vía OpenVINO (NCS1) y variantes ONNX/GGUF/FP32 |
| Parametros totales | no disponible (no es un modelo neuronal con pesos densos convencionales; el artefacto nativo pesa 480 bytes) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (Needle 3 tokens) |
| Tipos de cuantizacion | fp16 (tag declarado); FP32 en la variante de referencia; sin datos de INT8/INT4 |
| Idiomas soportados | en (inglés) |
| Licencia | mit-and-apache-2.0 (declarada como `license:other` con `license_name: mit-and-apache-2.0`) |
| Formato de pesos | OpenVINO (NCS1 nativo), ONNX, GGUF, FP32 denso; contenedor propietario `.m8b` para el runtime nativo |

## Arquitectura y entrenamiento

La arquitectura no es un transformer ni un MoE: es una cabeza de decisión determinista que emite tres campos (`may_route`, `category`, `action`) a partir de evidencia extraída por el host. La model card describe seis builds nativos de la misma política con tamaños distintos: compacta de 480 bytes, radix Gather de 512 bytes, convolución empaquetada de 1.536 bytes, lookup de 1.728 bytes, puertas booleanas de 3.776 bytes y referencia densa de 4.480 bytes. La build compacta es 32 bytes menor que la build radix con padding. El release compacto junto con el tokenizador compartido suma 24.111 bytes.

No se documenta un proceso de entrenamiento con tokens, composición de dataset ni RLHF/DPO. El modelo se presenta como un motor de reglas ("rule-engine") y "decision-model", con una política de soporte definida en `support.json`. El host cuenta tokens y extrae evidencia; el dispositivo ejecuta únicamente la cabeza de decisión. La innovación técnica destacable es la compresión extrema (480 bytes) manteniendo el comportamiento de la política y el soporte de contexto de 131.072 tokens con rechazo explícito de append que exceda el límite, preservando el estado previo del documento.

## Capacidades

- Decisión booleana de enrutamiento (`may_route`) con categoría (`category`) y acción propuesta (`action`).
- Procesamiento de documentos de hasta 131.072 tokens con extracción de evidencia en el host.
- Modo `--serve` para lotes: una línea JSON con un array `documents`.
- Modo `--stream` para actualizaciones incrementales: `{"append":"next fragment"}` por línea, con rechazo de appends que superen el límite y preservación del estado previo.
- Veto tardío: una instrucción posterior puede anular una propuesta previa (por ejemplo, "Do not route." devuelve `false`, `billing`, `null`).
- Abstención cuando no hay evidencia: "General help requested." devuelve `false`, `null`, `null`.
- Tres casos de decisión documentados: aprobar revisión de facturación, anular acción propuesta y abstenerse sin evidencia.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (el modelo emite una decisión, no una cadena de razonamiento).
- Capacidades multilingües: solo inglés.
- Capacidades especiales: despliegue en Intel NCS1 físico con OpenVINO 2020.3.2, Python 3.7, NumPy y SentencePiece 0.1.99.

## Casos de uso

- Enrutamiento de tickets de soporte: el host extrae la evidencia del ticket y el modelo devuelve `may_route`, `category` y `action` para dirigir el caso al equipo adecuado; es adecuado por su latencia de 6,43 ms p50 en NCS1 físico para 128 decisiones cortas.
- Veto de acciones propuestas en pipelines de automatización: una instrucción posterior ("Do not route.") anula la propuesta previa, lo que permite implementar revisiones humanas o políticas de seguridad sin reejecutar el modelo.
- Abstención controlada ante evidencia insuficiente: devuelve `false`, `null`, `null` cuando la entrada no contiene evidencia, evitando acciones no fundamentadas en flujos automatizados.
- Procesamiento de documentos largos en el borde: con 131.072 tokens de contexto y 44,24 ms p50 en NCS1 físico para una autorización fresca de contexto completo, encaja en dispositivos de bajo consumo que no pueden alojar un LLM.
- Clasificación por lotes en CPU: el modo `--serve` con array `documents` permite clasificar lotes con la variante ONNX (192 bytes) bajo ONNX Runtime en CPU, con 3,91 ms p50 para 128 decisiones cortas.
- Actualizaciones incrementales de documentos: el modo `--stream` con `{"append":"next fragment"}` permite construir el documento por fragmentos, rechazando los que excedan 131.072 tokens y conservando el estado anterior.
- Despliegue en hardware heredado: la build nativa de 480 bytes corre en el Intel Neural Compute Stick original (Myriad 2) con OpenVINO 2020.3.2, útil para flotas de dispositivos de borde ya desplegadas.

## Benchmarks y rendimiento

La model card reporta mediciones sobre un host Intel Core i7-12650H con Windows, 31 repeticiones calentadas por carga de trabajo, mismo tokenizador y misma extracción de evidencia. El release pasó las 128 asignaciones de la política de soporte en un NCS1 físico, incluyendo fixtures de contexto completo, un veto tardío y rechazo a 131.073 tokens.

| Backend | Artefacto de decisión | 128 decisiones cortas, p50 / p95 | Autorización fresca de 131.072 tokens, p50 / p95 |
|---|---:|---:|---:|
| NCS1 físico, una petición | Ejecutable nativo de 512 bytes | 6,43 / 10,73 ms | 44,24 / 55,55 ms |
| OpenVINO CPU, Gather emparejado | ONNX fuente de 258 bytes | 3,91 / 5,99 ms | 44,25 / 55,24 ms |
| Intérprete booleano CPU | Política fuente de 714 bytes | 4,57 / 8,26 ms | 39,26 / 49,48 ms |
| Lookup CPU | Tabla generada de 128 bytes | 3,82 / 6,00 ms (p95 truncado en la información disponible) | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido convencional; el artefacto nativo ocupa 480 bytes y la variante ONNX 192 bytes, por lo que no requiere VRAM dedicada.
- GPU recomendadas: no aplica; el despliegue objetivo es Intel NCS1 (Myriad 2) y CPU.
- Cabe en consumer GPU: no aplica; el modelo está diseñado para CPU y aceleradores de borde.
- Opciones de despliegue: OpenVINO 2020.3.2 con NCS1 físico (Windows, Python 3.7, NumPy, SentencePiece 0.1.99); ONNX Runtime en CPU; lector CPU incluido para GGUF; referencia FP32 densa.
- Latencia y throughput: 6,43 ms p50 / 10,73 ms p95 para 128 decisiones cortas en NCS1 físico; 44,24 ms p50 / 55,55 ms p95 para autorización fresca de 131.072 tokens; 3,91 ms p50 / 5,99 ms p95 en OpenVINO CPU con Gather emparejado.
- Tamaño del release compacto junto con el tokenizador compartido: 24.111 bytes.

## Comparativa con modelos similares

| Modelo | Parámetros / tamaño | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MagicEightBall (NCS1) | 480 bytes (nativo), 512 bytes (stock) | 131.072 tokens | 6,43 ms p50 en 128 decisiones cortas (NCS1 físico) | mit-and-apache-2.0 | Hugging Face (0 descargas) |
| Bonsai | 300 bytes | no disponible | no disponible | no disponible | Publicación PMLR |
| FastGRNN | 1 KB | no disponible | no disponible | no disponible | Publicación NeurIPS 2018 |
| fastText.zip | 16 KiB | no disponible | no disponible | no disponible | arXiv 1612.03651 |

La model card advierte que los ejemplos publicados tienen cargas de trabajo y límites de almacenamiento distintos; la comparativa de seis builds nativos compara la misma política en el mismo hardware.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre, solo tres campos de decisión (`may_route`, `category`, `action`).
- Solo soporta inglés; no hay capacidades multilingües documentadas.
- La extracción de evidencia y el conteo de tokens recaen en el host, no en el modelo; el comportamiento depende de esa implementación externa.
- La licencia se declara como `license:other` con nombre "mit-and-apache-2.0"; conviene revisar el archivo LICENSE antes de uso comercial, ya que la combinación de dos licencias puede imponer condiciones adicionales.
- El despliegue nativo requiere una cadena de herramientas específica (OpenVINO 2020.3.2, Python 3.7, NumPy, SentencePiece 0.1.99) y hardware Intel NCS1, lo que limita la portabilidad.
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de uso en producción por terceros.
- No se documentan sesgos conocidos ni tasas de alucinación; al ser un motor de reglas determinista, el riesgo de alucinación no aplica en el sentido habitual, pero sí el de decisiones incorrectas si la política o la extracción de evidencia son erróneas.
- El límite de 131.072 tokens es estricto: un append que lo exceda se rechaza y se conserva el estado previo del documento.
- No hay datos publicados de benchmarks estándar (MMLU, HumanEval, GSM8K) que permitan comparar con modelos de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/tablinum/MagicEightBall
- Variante ONNX: https://huggingface.co/tablinum/MagicEightBall-ONNX
- Variante FP32: https://huggingface.co/tablinum/MagicEightBall-FP32
- Variante GGUF: https://huggingface.co/tablinum/MagicEightBall-GGUF
- Space The Break Room: https://huggingface.co/spaces/tablinum/The-Break-Room
- Colección The Break Room: https://huggingface.co/collections/tablinum/the-break-room-6b0227343f3237d2a8c08b7f
- Guía de configuración MyriadForge: https://github.com/chadstthomas-svg/myriadforge/blob/main/docs/NCS1_ROADMAP.md
- Paper Bonsai: https://proceedings.mlr.press/v70/kumar17a/kumar17a.pdf
- Paper FastGRNN: https://proceedings.neurips.cc/paper_files/paper/2018/file/ab013ca67cf2d50796b0c11d1b8bc95d-Paper.pdf
- Paper fastText.zip: https://arxiv.org/pdf/1612.03651#page=7
