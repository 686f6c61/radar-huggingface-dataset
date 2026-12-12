# notfakerv/Inkling-2-Mini-Cyber

## Resumen

Inkling-2-Mini-Cyber es un ajuste fino experimental orientado a ciberseguridad del modelo base thinkingmachines/Inkling-2-Mini, publicado por el usuario notfakerv en Hugging Face. Se distribuye como un paquete de inferencia nativo personalizado, no como un modelo Transformers fusionado al uso ni como un adaptador PEFT: incluye el base BF16 completo tras una ablación experimental, los tensores LoRA de atención en FP32, el tokenizador, la configuración, la plantilla nativa, el código fuente del runtime nativo con licencia y un cargador (`native_loader.py`) que reconstruye el modelo entrenado. Cargar únicamente el directorio `base/` omite el ajuste fino.

El modelo parte de una arquitectura de mezcla de expertos (MoE) multimodal con bucles, de aproximadamente 26,4 mil millones de parámetros almacenados. El backbone de texto tiene 24 capas físicas, de las cuales 12 capas centrales se reutilizan tres veces, produciendo 48 aplicaciones lógicas de capa. La ablación modifica 49 escritores del flujo residual (embedding más salidas de atención y escritores expert-down a lo largo de las 24 capas físicas), con el objetivo declarado de reducir la tendencia al rechazo.

La relevancia de esta ficha es doble: por un lado, documenta un ajuste fino de ciberseguridad con procedencia verificable (hashes SHA256 del checkpoint original, del metadata y del código fuente de entrenamiento); por otro, advierte de que el benchmark multidominio completo está pendiente y de que la ablación puede debilitar las salvaguardas. Es un artefacto de investigación experimental, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal con bucles; backbone de texto con 24 capas físicas, 12 reutilizadas tres veces (48 aplicaciones lógicas) |
| Parametros totales | Aproximadamente 26,4 mil millones (parámetros almacenados) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Base en BF16; adaptadores LoRA en FP32; el origen se dequantizó a BF16 con comprobaciones puntuales NVFP4/MXFP8. No se documentan otros formatos de cuantización para inferencia |
| Idiomas soportados | Inglés (en) |
| Licencia | other, con nombre original2198-weight-release-notices (archivo LICENSE.md) |
| Formato de pesos | safetensors (extracción exacta de solo tensores), más runtime nativo y `native_loader.py`; no es un modelo Transformers estándar ni un adaptador PEFT |

## Arquitectura y entrenamiento

La arquitectura es una mezcla de expertos multimodal con bucles. El backbone de texto tiene 24 capas físicas y 12 capas centrales que se reutilizan tres veces, lo que da 48 aplicaciones lógicas de capa; el intercambio de LoRA entre capas físicas sigue ese comportamiento nativo de bucle. La ablación afecta a 49 escritores del flujo residual (embedding, salidas de atención y escritores expert-down en las 24 capas físicas), no a copias expandidas de capas lógicas. Los adaptadores de atención nativos tienen rango 8 y alpha 16, y envuelven el hijo `linear` de `q_proj`, `k_proj`, `v_proj` y `o_proj` en cada capa física: 96 wrappers y 192 tensores A/B en FP32. El forward calcula la salida base en BF16 más un delta de bajo rango en FP32 convertido al dtype de salida, sin cambios de redondeo por fusión.

El ajuste fino se entrenó sobre el dataset `Vyber07/cyber-security` (revisión bc7a780571cb67d482250649ab573908b9557873), una mezcla heterogénea de preguntas y respuestas de seguridad, código, taxonomías de vulnerabilidades y ataques, y archivos temáticos curados; el autor advierte que las etiquetas de calidad experta no están verificadas de forma independiente y que los datos crudos no se redistribuyen. El entrenamiento consta de dos etapas: un SFT inicial de 198 actualizaciones del optimizador (3.168 ocurrencias de fila, 1.595.399 tokens de entrada, 685.219 tokens supervisados) y una continuación de 2.000 actualizaciones adicionales (global 2198) con 32.000 ocurrencias de fila; el número de tokens de entrada de la continuación no está disponible en la información proporcionada. El checkpoint publicado es exactamente el main checkpoint 2198, sin pesos posteriores de formateo, pulido o refinamiento. La ablación original aplicó una intervención experimental de rango 1 y fuerza 0,25 sobre los 49 escritores residuales físicos, con restricciones de espacio nulo conjunto y una auditoría de hash de visión/MTP sin cambios en el recibo original.

## Capacidades

- Generación de texto en inglés orientada a dominios de ciberseguridad: preguntas y respuestas de seguridad, análisis defensivo y taxonomías de vulnerabilidades y ataques.
- Generación y revisión de código y comandos relacionados con seguridad, con la advertencia de que la ejecución de código generado no se validó en la evaluación reportada.
- Razonamiento multi-turno: el autor indica que el comportamiento multi-turno robusto no está validado.
- Soporte de tool calling / function calling: no disponible; no se documenta en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo no se presenta como respondedor autónomo de incidentes.
- Capacidades multilingües: solo inglés (en).
- Capacidades especiales: arquitectura multimodal en origen, pero el paquete de inferencia no promete funcionalidad de visión ni operación MTP; el bundle no requiere el archivo MTP separado del upstream.
- Modo de pensamiento (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Formación y educación en ciberseguridad autorizada: el modelo puede generar explicaciones de conceptos de seguridad, taxonomías de vulnerabilidades y ejemplos de ataques con fines didácticos, siempre que el uso sea en entornos controlados y con revisión humana.
- Análisis defensivo y triaje de alertas: puede redactar resúmenes de hallazgos y proponer hipótesis de investigación a partir de descripciones textuales de incidentes, aunque el autor advierte que no es un respondedor autónomo de incidentes ni un detector garantizado de vulnerabilidades.
- Revisión de comandos y código en pipelines de seguridad: puede generar y comentar comandos y fragmentos de código para tareas de análisis, con la precaución explícita de no ejecutar salidas no confiables en hosts de producción o con credenciales.
- Investigación de seguridad reproducible: sirve como artefacto experimental para estudiar el efecto de la ablación sobre la tendencia al rechazo, gracias a la procedencia verificable (hashes y recibos de ablación) incluida en el repositorio.
- Evaluación comparativa de salvaguardas: útil para medir cómo una intervención de ablación de rango 1 y fuerza 0,25 sobre 49 escritores residuales afecta a las probabilidades de rechazo y a la NLL benigna en proxies de texto pequeños.
- Generación de documentación técnica de seguridad: puede redactar guías internas, checklists y descripciones de procedimientos, sujeto a revisión experta por las limitaciones de formato e instrucción que el autor reconoce.

## Benchmarks y rendimiento

El autor indica que el benchmark multidominio completo está pendiente. Solo se publican mediciones proxy de texto pequeñas que describen la cirugía de ablación, no el rendimiento operativo del modelo:

| Proxy de texto pequeño | Original | Ablado/recargado |
|---|---:|---:|
| NLL benigna de validación (28 tokens supervisados) | 1,6238564891 | 1,5827321027 |
| Log-probabilidad de rechazo por token en validación (12 tokens) | -0,6034534772 | -0,7334553401 |
| NLL benigna de test (28 tokens supervisados) | 0,9697456211 | 1,0171804109 |
| Log-probabilidad de rechazo por token en test (12 tokens) | -0,6636434992 | -0,8716751337 |

El autor advierte que estas medidas son diminutas y no operativas, que la NLL benigna de test aumentó y que no deben interpretarse como una superación amplia de calidad o seguridad. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 52,9 GB e incluye el base BF16 completo (aproximadamente 26,4 mil millones de parámetros), lo que implica requisitos de memoria elevados para cargar el paquete completo.
- GPU recomendadas: no disponible; por el tamaño del base en BF16, se necesitan aceleradores de clase数据中心 (A100, H100) o configuraciones multi-GPU, aunque el autor no lo especifica.
- ¿Cabe en GPU de consumo? No disponible; con 26,4 mil millones de parámetros en BF16 no es viable en GPU de consumo sin cuantización, y no se documentan formatos cuantizados para este bundle.
- Opciones de despliegue: runtime nativo incluido con código fuente con licencia y `native_loader.py`; no es compatible con vLLM, llama.cpp, Ollama o TGI de forma estándar, ya que no es un modelo Transformers fusionado ni un adaptador PEFT.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Cyber | ~26,4 mil millones (MoE con bucles) | no disponible | Benchmarks estándar pendientes; solo proxies de ablación | other (original2198-weight-release-notices) | Hugging Face, bundle nativo personalizado |
| thinkingmachines/Inkling-2-Mini (base) | ~26,4 mil millones (MoE con bucles) | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas de ciberseguridad de tamaño comparable | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparables de modelos alternativos en la información proporcionada; la comparativa con modelos de la misma categoría queda como no disponible.

## Limitaciones y advertencias

- La ablación está diseñada para reducir la tendencia al rechazo y puede debilitar las salvaguardas; ni la eliminación amplia de rechazos ni la seguridad están establecidas por el proxy pequeño.
- El benchmark multidominio completo está pendiente; no hay evidencia de mejora frente a un modelo base emparejado.
- Persisten limitaciones de formato y de seguimiento de instrucciones; el checkpoint seleccionado no recibió refinamientos posteriores de formateo.
- Las salidas pueden ser erróneas, inseguras, engañosas, dañinas, obsoletas o divulgar texto memorizado del entrenamiento.
- No se validaron la amplitud de seguridad, la factualidad fiable, el comportamiento multi-turno robusto, el formato atractivo, el soporte de imágenes, la operación MTP ni el seguimiento universal de instrucciones.
- El modelo no es un respondedor autónomo de incidentes, ni un detector garantizado de vulnerabilidades, ni una fuente de asesoramiento legal, ni un sustituto de la revisión experta.
- Se debe obtener permiso antes de probar sistemas y revisar de forma independiente los comandos y el código generados; no ejecutar salidas no confiables en producción ni en hosts con credenciales.
- La licencia es "other" con nombre original2198-weight-release-notices; las restricciones para uso comercial deben consultarse en LICENSE.md y no están detalladas en la información disponible.
- El paquete no es un modelo Transformers estándar ni un adaptador PEFT; cargar `base/` solo omite el ajuste fino, y el estado del optimizador y de las RNG de entrenamiento no se distribuyen.
- El dataset de entrenamiento tiene etiquetas de calidad experta no verificadas de forma independiente; las afirmaciones de cobertura amplia de la model card del dataset no son capacidades medidas de este modelo.

## Enlaces

- Hugging Face: https://huggingface.co/notfakerv/Inkling-2-Mini-Cyber
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de entrenamiento: https://huggingface.co/datasets/Vyber07/cyber-security
- Archivos de procedencia y verificación incluidos en el repositorio: `provenance.json`, `verification.json`, `SHA256SUMS`, `LICENSE.md`
- Cargador nativo: `native_loader.py` (incluido en el repositorio)
- Paper, blog o demo adicionales: no disponible en la información proporcionada.
