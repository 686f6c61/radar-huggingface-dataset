# Pawora/drawing-extraction-qwen3.5-2b

## Resumen

drawing-extraction-qwen3.5-2b es un ajuste fino supervisado del modelo multimodal Qwen3.5-2B, desarrollado por Pawora dentro del proyecto drawing-extraction-vlm. Su proposito es convertir un plano de ingenieria 2D (PDF o imagen renderizada) en un unico registro JSON estructurado que recoge cotas con tolerancias, ajustes, tolerancias geometricas, acabado superficial, cajetin y lista de piezas. El problema que aborda es la digitalizacion de documentacion tecnica de fabricacion, una tarea donde los modelos generalistas rinden muy por debajo porque exigen extraccion literal de simbolos y convenciones ISO/ASME.

El modelo parte de la revision `15852e8c` de Qwen3.5-2B, con 2.274.069.824 parametros, y se ha entrenado mediante LoRA de rango 16 fusionada en los pesos base en BF16. El entrenamiento usa 2.000 laminas sinteticas generadas por el propio proyecto (1.000 planos, layout `iso_a3_v1`, versiones limpias y con dano de escaneo), sin planos reales ni salidas de profesor. El adaptador afecta a las proyecciones de atencion, atencion lineal y MLP del modelo de lenguaje; el codificador visual permanece congelado.

Es relevante ahora porque demuestra un patron muy concreto: un modelo pequeno especializado supera a un 9B generico en el dominio exacto de entrenamiento (F1 de campos criticos 0,892 frente a 0,841), pero se degrada drasticamente fuera de ese dominio (0,282 frente a 0,511 en planos reales). Es un caso de estudio util sobre especializacion estrecha, sobre el valor del dato sintetico controlado y sobre los limites de transferencia a distribuciones reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5-2B: codificador visual + modelo de lenguaje con atencion lineal), ajuste fino LoRA fusionado |
| Parametros totales | 2.274.069.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion; el autor documenta cortes de respuesta en el limite de 4096 tokens de generacion |
| Tipos de cuantizacion | BF16 (este repositorio); W4A16 en el repositorio `Pawora/drawing-extraction-qwen3.5-2b-w4a16` |
| Idiomas soportados | no disponible; las laminas de entrenamiento y prueba estan en ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |
| Parametros entrenables | 15,6 M (LoRA rank 16, alpha 16, sin dropout) |
| Tamano del repositorio | 4,6 GB |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura de Qwen3.5-2B: un codificador visual acoplado a un modelo de lenguaje que combina atencion estandar con atencion lineal. El ajuste se realiza con LoRA de rango 16 y alpha 16 sobre las proyecciones de atencion, atencion lineal y MLP del modelo de lenguaje, dejando congelado el codificador visual. Son 15,6 millones de parametros entrenables, con tasa de aprendizaje 1e-4, una sola epoca, 250 pasos de optimizador y aproximadamente 3 horas en una RTX 3090. Posteriormente el adaptador se fusiona en los pesos base en BF16: cambian 150 de los 632 tensores y, tras recargar, cada tensor es bit a bit identico al modelo fusionado en memoria.

Los datos son 2.000 laminas generadas (1.000 dibujos con layout `iso_a3_v1`, en version limpia y con dano de escaneo), con etiquetas procedentes del propio generador. No se emplean planos reales, salidas de profesor ni contenido de terceros, y las semillas son disjuntas respecto al benchmark congelado. El prompt esperado es `extract-v3` y la entrada debe renderizarse con un lado largo de 2560 px; la salida es un unico registro JSON con esquema `drawing-extraction/v1`. El autor documenta hashes SHA-256 del adaptador y de los pesos para verificacion de reproducibilidad.

## Capacidades

- Extraccion de informacion estructurada desde planos 2D a un unico registro JSON: cotas con tolerancias, ajustes, tolerancias geometricas, acabado superficial, cajetin y lista de piezas.
- Lectura de laminas en convenciones ISO y ASME tal como las dibuja el generador del proyecto.
- Procesamiento de imagenes con ruido de escaneo, ya que el entrenamiento incluye versiones danadas.
- Generacion conversacional en formato imagen-texto a texto mediante transformers.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso con agentes.
- No se documenta modo thinking, audio ni otras capacidades especiales.
- Capacidad multilingue: no disponible; el entrenamiento y la evaluacion son en ingles.

## Casos de uso

- Digitalizacion de planos con plantilla CAD fija: si la empresa usa una plantilla estable y cercana a `iso_a3_v1`, el modelo convierte cada lamina en un registro JSON con F1 de campos criticos de 0,892 en el conjunto de prueba, lo que permite poblar bases de datos de fabricacion de forma semiautomatica.
- Validacion de cotas antes de mecanizar: extraer cotas y tolerancias a JSON permite comparar contra el modelo CAD y detectar discrepancias antes de lanzar una orden de fabricacion, siempre con revision humana dado el caracter no sustitutivo del modelo.
- Poblado de sistemas PLM o ERP: el esquema `drawing-extraction/v1` encaja en pipelines que necesitan lista de piezas y cajetin estructurados, reduciendo la introduccion manual de datos en entornos con plantilla controlada.
- Procesamiento por lotes de documentacion historica: con 0,433 laminas/s a 32 peticiones concurrentes en una RTX 3090 en BF16, o 0,853 laminas/s con la variante W4A16 servida por vLLM, es viable reprocesar archivos de planos generados por la misma herramienta CAD.
- Control de calidad de escaneos: al tolerar ruido de escaneo, puede usarse para verificar que un PDF escaneado conserva las cotas y el cajetin legibles antes de archivarlo.
- Prototipado e investigacion sobre extraccion de documentos tecnicos: sirve como linea base reproducible (adaptador y pesos con hash publicado) para comparar estrategias de dato sintetico frente a datos reales.
- No recomendado para atencion al cliente, generacion de codigo, matematicas generales ni tareas conversacionales abiertas: el ajuste esta orientado exclusivamente a la extraccion de planos.

## Benchmarks y rendimiento

Resultados publicados por el autor en el split `test`, F1 de campos criticos, evaluador 1.2.0:

| Configuracion | Todos (540) | Generados (480) | Reales (60) |
|---|---|---|---|
| Este modelo | 0,892 | 0,916 | 0,282 |
| Qwen3.5-2B sin ajustar | 0,040 | 0,041 | 0,016 |
| Qwen3.5-9B sin ajustar | 0,841 | 0,855 | 0,511 |
| Profesor: Qwen3.8 27B Q4 | 0,904 | 0,919 | 0,484 |

Los planos generados incluyen dos layouts no vistos en entrenamiento (uno en pulgadas). Los 60 planos reales proceden de una unica fuente publica (CC BY 4.0) y sus intervalos son amplios (0,19-0,38 para este modelo). Rendimiento de inferencia en una RTX 3090 con PyTorch BF16: 0,078 laminas/s con una peticion y 0,433 laminas/s con 32 peticiones concurrentes; la variante W4A16 servida con vLLM alcanza 0,853 laminas/s a 32 peticiones concurrentes.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5 GB en BF16 para los 2,27 mil millones de parametros mas el codificador visual y el contexto; la variante W4A16 reduce la huella a alrededor de 2-3 GB.
- GPU recomendadas: RTX 3090 (validada por el autor), RTX 4090, A100 o H100 para mayor throughput; cualquier GPU con 8 GB o mas en BF16.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8 GB de VRAM en BF16 y en tarjetas con 4-6 GB usando la variante W4A16.
- Opciones de despliegue: transformers (backend validado por el autor con el comando `drawing-predict`), vLLM para la variante W4A16; llama.cpp u Ollama no estan documentados para este repositorio.
- Latencia y throughput: 0,078 laminas/s a una peticion y 0,433 a 32 concurrentes en RTX 3090 BF16; 0,853 laminas/s a 32 concurrentes con W4A16 en vLLM.
- Entrada: lamina renderizada con lado largo de 2560 px y prompt `extract-v3`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 campos criticos (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drawing-extraction-qwen3.5-2b | 2,27 B | no disponible | 0,892 total / 0,282 reales | Apache-2.0 | Hugging Face |
| Qwen3.5-2B sin ajustar | 2 B | no disponible | 0,040 total / 0,016 reales | Apache-2.0 | Hugging Face |
| Qwen3.5-9B sin ajustar | 9 B | no disponible | 0,841 total / 0,511 reales | no disponible | Hugging Face |
| Qwen3.8 27B Q4 (profesor) | 27 B | no disponible | 0,904 total / 0,484 reales | no disponible | no disponible |

La comparativa se limita a los modelos incluidos en la evaluacion del autor; no se dispone de datos de otros extractores de planos para contrastar.

## Limitaciones y advertencias

- Fuerte brecha de generalizacion: F1 de 0,282 en planos reales frente a 0,916 en generados; el autor lo desaconseja explicitamente para planos reales de layouts desconocidos y senala que el 9B sin ajustar los lee mejor.
- Diagnostico conocido: el modelo pierde ceros finales y traslada clases de rosca a ajustes; la correccion probada no transfirio a planos reales.
- Los 60 planos reales de prueba proceden de una unica fuente, por lo que sus intervalos son amplios y la estimacion es poco robusta.
- Las respuestas pueden truncarse en el limite de 4096 tokens en laminas densas (2 de 60 planos reales de prueba).
- Solo se documentan laminas en ingles con convenciones ISO y ASME tal como las dibuja el generador del proyecto.
- Riesgo de alucinacion en simbolos y tolerancias no presentes en el plano; el autor advierte que no sustituye la verificacion de cotas antes de fabricar.
- Sesgos especificos no documentados; al entrenarse solo con datos sinteticos, hereda las convenciones y errores del generador.
- Licencia Apache-2.0, igual que el modelo base, permite uso comercial; los datos de entrenamiento tambien estan cubiertos por Apache-2.0 segun el autor.
- Para produccion se recomienda la variante W4A16 con vLLM por throughput, manteniendo revision humana en la validacion de cotas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Pawora/drawing-extraction-qwen3.5-2b
- Variante W4A16: https://huggingface.co/Pawora/drawing-extraction-qwen3.5-2b-w4a16
- Repositorio del proyecto: https://github.com/pawel-orawiec/drawing-extraction-vlm
- Resumen de evaluacion: https://github.com/pawel-orawiec/drawing-extraction-vlm/blob/main/artifacts/test/summary.md
- Diagnostico de la brecha en planos reales: https://github.com/pawel-orawiec/drawing-extraction-vlm/blob/main/docs/specs/p1-2r-real-gap.md
- Especificacion del ajuste fino: https://github.com/pawel-orawiec/drawing-extraction-vlm/blob/main/docs/specs/p1-2-finetune.md
- Esquemas de salida: https://github.com/pawel-orawiec/drawing-extraction-vlm/tree/main/src/drawing_extraction/schemas
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
