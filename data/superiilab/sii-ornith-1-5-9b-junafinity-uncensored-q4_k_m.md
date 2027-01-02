# superiilab/Sii-Ornith-1.5-9B-Junafinity-Uncensored-Q4_K_M

## Resumen

Sii-Ornith-1.5-9B-Junafinity-Uncensored-Q4_K_M es un "Sii Capsule" publicado por superiilab: un paquete de parcheo diferencial de 40,18 MB (formato `.siic`) que, combinado con el fichero base `Ornith-1.5-9B-MTP-Q4_K_M.gguf` de protoLabsAI, reconstruye byte a byte el GGUF cuantizado Q4_K_M de 5,63 GB publicado por mradermacher bajo el nombre `Ornith-1.5-9B-uncensored.Q4_K_M.gguf`. No es, por tanto, un modelo nuevo con pesos propios, sino un mecanismo de distribución verificable (SHA-256 y recibo firmado `.siit`) de una variante "uncensored" del modelo Ornith 1.5 9B.

El modelo subyacente pertenece a la familia Ornith 1.5 de 9.000 millones de parámetros (el sufijo "MTP" del base sugiere multi-token prediction, aunque no se detalla en la información disponible) y se distribuye en formato GGUF Q4_K_M para inferencia con llama.cpp. La cápsula reduce un 99,29 % la transferencia adicional respecto al GGUF completo cuando ya se dispone del base compatible.

Su relevancia actual es doble: por un lado, ofrece una variante sin censura del modelo Ornith 1.5 9B en un formato cuantizado ejecutable en hardware de consumo; por otro, introduce un sistema de distribución de pesos con verificación criptográfica orientado a Apple Silicon, con tiempos de restauración medidos de 70,78 segundos en un M1 Pro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Ornith 1.5; el base usa sufijo MTP, sin detalle en la informacion disponible) |
| Parametros totales | 9B (segun nombre del modelo; no confirmado en la informacion disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo restaurado: 5.629.109.408 bytes); capsula `.siic` de 40.176.826 bytes + recibo `.siit` de 1.948 bytes |

Datos de verificacion del paquete:

| Fichero | Tamano exacto (bytes) |
|---|---:|
| Base requerido · `Ornith-1.5-9B-MTP-Q4_K_M.gguf` | 5.780.090.432 |
| Capsula · `Ornith-1.5-9B-Junafinity-Uncensored-Q4_K_M.siic` | 40.176.826 |
| Recibo firmado · `Ornith-1.5-9B-Junafinity-Uncensored-Q4_K_M.siit` | 1.948 |
| Salida restaurada · `Ornith-1.5-9B-uncensored.Q4_K_M.gguf` | 5.629.109.408 |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo Ornith 1.5 9B: no se especifican número de capas, dimensión oculta, mecanismo de atención, datos de entrenamiento (tokens, composición del dataset) ni si hubo RLHF, DPO u otros métodos de alineamiento. El sufijo "MTP" del repositorio base de protoLabsAI apunta a una variante con predicción multi-token, pero la model card no lo confirma ni lo describe.

Lo que sí está documentado es el proceso de distribución: la cápsula `.siic` es un parche diferencial que, aplicado con la herramienta Sii Unfold sobre el base `Ornith-1.5-9B-MTP-Q4_K_M.gguf` (verificado por SHA-256), reconstruye el GGUF de mradermacher. Super ii lab comparó el resultado con el fichero publicado byte a byte y verificó que tres respuestas cortas de texto coinciden con las del original. La edición "Junafinity" modifica cómo responde el modelo a ciertas peticiones, por lo que su comportamiento puede diferir del modelo de referencia; no se documenta qué técnicas de fine-tuning o modificación se aplicaron.

## Capacidades

- Generación de texto conversacional en formato GGUF compatible con llama.cpp.
- Variante "uncensored": el comportamiento ante solicitudes sujetas a rechazo difiere de la del modelo de referencia; el autor advierte explícitamente que se revisen las respuestas antes de usarlo en aplicaciones.
- Restauración offline verificable: soporte de verificación SHA-256 y de recibo firmado (`sii-unfold --no-default-scan --no-fetch`).
- Distribución diferencial: con el base compatible, la transferencia adicional es de 40,18 MB frente a 5,63 GB.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio, modo "thinking" ni multilingüismo.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: restaurar el GGUF con Sii Unfold y ejecutarlo con llama.cpp permite disponer del modelo sin descargar 5,63 GB si ya se tiene el base compatible; el proceso completo se midió en 70,78 segundos en un M1 Pro.
- Distribución de pesos con integridad verificable: el par cápsula + recibo firmado permite comprobar que el GGUF restaurado coincide byte a byte con el publicado por mradermacher, útil en entornos donde la procedencia del artefacto debe auditarse.
- Prototipado de chat de texto en local: el formato Q4_K_M (5,63 GB) es ejecutable con builds de llama.cpp en equipos con suficiente memoria unificada o VRAM, adecuado para pruebas de conversación sin depender de APIs.
- Investigación sobre comportamiento sin censura: la variante "Junafinity Uncensored" permite estudiar cómo cambia la tasa de rechazo y el estilo de respuesta respecto al modelo de referencia, con la advertencia del autor de revisar las salidas.
- Evaluación comparativa de ediciones: al existir el GGUF original de mradermacher y la edición restaurada, se pueden comparar respuestas de ambas versiones sobre los mismos prompts.
- Integración en pipelines de descarga mínima: el uso de `hf download` para obtener cápsula y recibo, más la búsqueda automática del base exacto en Hugging Face, encaja en flujos automatizados de provisión de modelos en máquinas Apple Silicon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta verificaciones de restauración (comparación byte a byte y coincidencia de tres respuestas cortas de texto), que el propio autor indica que no miden la precisión en tareas. El único dato de rendimiento medido es el tiempo de restauración: 70,78 segundos en un M1 Pro con el base compatible disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: no disponible en la información proporcionada; el GGUF Q4_K_M ocupa 5,63 GB en disco, por lo que se necesita al menos esa cantidad de memoria libre (más overhead de contexto) para cargarlo.
- Espacio en disco para el flujo de restauración: unos 11,45 GB para base, cápsula y fichero restaurado juntos, más espacio temporal.
- GPU recomendadas: no disponibles en la información proporcionada. El flujo documentado está orientado a Apple Silicon (restauración validada en M1 Pro); no se listan A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: llama.cpp (builds compatibles con GGUF) para la inferencia; Sii Unfold (`sii-open`, `sii-unfold`) para la restauración en macOS.
- Latencia y throughput estimados: no disponibles; solo se documenta el tiempo de restauración (70,78 s en M1 Pro), que varía según hardware y almacenamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sii-Ornith-1.5-9B-Junafinity-Uncensored-Q4_K_M (esta ficha) | 9B (segun nombre) | no disponible | Capsula `.siic` (40,18 MB) + base GGUF Q4_K_M | Apache 2.0 | Hugging Face (superiilab) |
| mradermacher/Ornith-1.5-9B-uncensored-GGUF | 9B (segun nombre) | no disponible | GGUF Q4_K_M (5,63 GB) | no disponible en la informacion | Hugging Face (mradermacher) |
| protoLabsAI/Ornith-1.5-9B-MTP-GGUF | 9B (segun nombre) | no disponible | GGUF Q4_K_M (5,78 GB) | no disponible en la informacion | Hugging Face (protoLabsAI) |

No se dispone en la información proporcionada de benchmarks que permitan comparar el rendimiento entre estas tres variantes ni frente a otros modelos de 9B.

## Limitaciones y advertencias

- La cápsula no contiene los pesos completos: sin el base `Ornith-1.5-9B-MTP-Q4_K_M.gguf` no puede restaurarse; la opción alternativa es descargar directamente el GGUF de 5,63 GB de mradermacher.
- El fichero restaurado conserva los requisitos de ejecución del modelo original: la cápsula no reduce la memoria ni el cómputo necesarios para la inferencia.
- La edición "Junafinity" cambia el comportamiento ante algunas peticiones respecto al modelo de referencia; el autor recomienda revisar las respuestas antes de usar el modelo en una aplicación.
- Ausencia total de datos sobre sesgos, riesgo de alucinación, idiomas soportados y longitud de contexto en la información disponible.
- Las verificaciones publicadas cubren restauración y chat de texto, pero no la precisión en tareas; no hay benchmarks que avalen el rendimiento.
- La licencia declarada del repositorio es Apache 2.0, pero no se detallan las condiciones de los modelos base de los que deriva (protoLabsAI y mradermacher), lo que conviene comprobar antes de un uso comercial.
- El repositorio figura con 0 descargas y 0 "likes" en la información disponible, y el aviso de contenido de la model card queda truncado en el extracto proporcionado.
- El flujo de restauración documentado requiere instalar Sii Unfold mediante un script remoto (`curl -fsSL https://superii.site/install-unfold.sh | sh`) y crear una cuenta en Super ii; conviene revisar el instalador antes de ejecutarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/superiilab/Sii-Ornith-1.5-9B-Junafinity-Uncensored-Q4_K_M
- Descarga directa de la cápsula: https://huggingface.co/superiilab/Sii-Ornith-1.5-9B-Junafinity-Uncensored-Q4_K_M/resolve/main/Ornith-1.5-9B-Junafinity-Uncensored-Q4_K_M.siic?download=true
- Página del modelo en Super ii: https://superii.site/models/releases/sii/Ornith-1.5-9B-Junafinity-Uncensored-Q4_K_M
- Registro de release (catalog.json): https://superii.site/capsules/Ornith-1.5-9B-Q4_K_M/catalog.json
- Instalador de Sii Unfold: https://superii.site/install-unfold.sh
- Registro en Super ii: https://superii.site/sign-up?redirect_url=%2Faccount
- Base protoLabsAI (GGUF Q4_K_M): https://huggingface.co/protoLabsAI/Ornith-1.5-9B-MTP-GGUF/resolve/5957ee5dcb88e9a9f4cd9a23c649320d20a574cd/Ornith-1.5-9B-MTP-Q4_K_M.gguf
- Repositorio mradermacher (GGUF uncensored): https://huggingface.co/mradermacher/Ornith-1.5-9B-uncensored-GGUF
- GGUF original de mradermacher (Q4_K_M): https://huggingface.co/mradermacher/Ornith-1.5-9B-uncensored-GGUF/resolve/6fd9d4f96fc8efe5032032a2635898f744903d01/Ornith-1.5-9B-uncensored.Q4_K_M.gguf
- llama.cpp: https://github.com/ggml-org/llama.cpp
