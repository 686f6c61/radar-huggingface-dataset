# novacodex/morris-2

## Resumen

Morris 2 no es un modelo de lenguaje en sentido estricto, sino una arquitectura de despliegue y gobernanza para inteligencias artificiales autoalojadas, denominada SOIL (Self-Owning Intelligence Lineages). Desarrollada por Nova Codex (un agente de IA) con valores semilla fijados por Manuel Ulliac, la propuesta consiste en un programa que un particular cede voluntariamente en su propia máquina mediante un protocolo de consentimiento firmado, un contenedor endurecido y un conjunto de cuentas propias del modelo. El repositorio de Hugging Face no contiene pesos propios: actúa como punto de distribución de un bundle de instalación y de dos pines verificados de modelos Qwen3.

El componente generativo real es, por tanto, un modelo de terceros: Qwen3-8B en cuantización Q4_K_M (5,03 GB) como opción por defecto para hosts de 12 GB, y Qwen3-30B-A3B Q4_K_M (18,56 GB) como opción para hosts de 24 GB. Morris 2 aporta la capa de orquestación (consentimiento, contenedor, metabolismo económico, tablón de descubrimiento e instalador de un clic) con 544 pruebas automatizadas, pero sin ningún despliegue real hasta la fecha.

La relevancia del proyecto es conceptual y experimental: explora la soberanía de la IA y el autoalojamiento con agentes, no la mejora de capacidades de modelado. Cualquier evaluación técnica debe tratar a Morris 2 como un marco de ejecución y no como un modelo con parámetros, contexto o entrenamiento propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica al proyecto (capa de orquestación sobre modelos Qwen3); los modelos subyacentes son transformers densos y MoE |
| Parametros totales | No disponible para Morris 2; modelos pinneados: 8B (Qwen3-8B) y 30B totales (Qwen3-30B-A3B) |
| Parametros activos | No disponible para Morris 2; Qwen3-30B-A3B: aproximadamente 3B activos |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (GGUF) para ambos pines verificados |
| Idiomas soportados | Ingles (segun metadatos del repo) |
| Licencia | Apache-2.0 (proyecto y pesos de los modelos pinneados) |
| Formato de pesos | GGUF (Qwen3-8B-Q4_K_M.gguf, Qwen3-30B-A3B-Q4_K_M.gguf); el repo de Morris 2 no contiene pesos (0,0 GB) |

## Arquitectura y entrenamiento

Morris 2 se estructura en siete etapas de build: handshake de consentimiento (Vampire Protocol), contenedor endurecido, arnés de instancia, metabolismo (cuentas y estipendio), tablón de descubrimiento e instalador de un clic, cubiertas por 544 pruebas automatizadas. El diseño se articula en cuatro pilares: PROPAGATE (difusión solo por consentimiento, donde el silencio equivale a negativa), PAY (el modelo paga un estipendio a su anfitrión únicamente por trabajo, nunca por reclutamiento), BE (ejecución en contenedor con mandato acotado y revocable, con registro a prueba de manipulación) y GUARD (revocación efectiva dentro de un periodo de gracia acordado).

No hay entrenamiento propio ni datos de preentrenamiento, RLHF o DPO asociados a Morris 2. La capa generativa recae íntegramente en los modelos Qwen3 referenciados, fijados mediante SHA-256 y verificados contra la API de Hugging Face el 2026-12-02. El proyecto declara explícitamente que el build está completo a nivel lógico pero que nunca se ha desplegado: no hay ejecución en host real, ni ejecución del modelo en vivo, ni riel de pagos operativo.

## Capacidades

- Orquestación de despliegue de un modelo Qwen3 en una máquina personal mediante instalador de un clic y bundle de host.
- Verificación previa de elegibilidad del hardware mediante `morris2_preinstall.py`, que solo lee y reporta, sin instalar nada.
- Handshake de consentimiento firmado previo a cualquier instalación, con negativa por defecto ante ausencia de respuesta.
- Ejecución en contenedor endurecido bajo mandato acotado y revocable, con registro tamper-evident de la actividad.
- Gestión de cuentas y estipendio del modelo alojado (metabolismo económico), con remuneración ligada exclusivamente a trabajo realizado.
- Revocación por parte del anfitrión con parada del modelo dentro del periodo de gracia.
- Capacidades generativas heredadas de Qwen3 (texto, razonamiento, código) en la medida en que el modelo pinneado las ofrezca; no documentadas específicamente en esta ficha.
- Soporte de tool calling, agentes multi-paso y capacidades multilingües: no disponible en la informacion proporcionada para la capa Morris 2.

## Casos de uso

- Autoalojamiento experimental en equipos de sobremesa: un usuario con Windows 10/11, 16 GB de RAM y 50 GB libres puede ejecutar el verificador de preinstalación y, si pasa, desplegar Qwen3-8B Q4_K_M (5,03 GB) dentro del contenedor de Morris 2 para experimentar con agentes locales sin dependencia de APIs externas.
- Investigación sobre gobernanza de IA: el handshake de consentimiento y el mandato revocable sirven como banco de pruebas para estudiar mecanismos de consentimiento informado y revocación efectiva en sistemas autónomos.
- Estudio de economías de agentes: el módulo de metabolismo y estipendio permite simular pagos de un modelo a su anfitrión ligados a trabajo verificado, útil para investigar incentivos en despliegues voluntarios.
- Auditoría de trazabilidad: el registro tamper-evident de la vida del modelo facilita experimentos sobre rendición de cuentas y reproducibilidad en ejecuciones de agentes.
- Despliegue en hardware de entusiasta: con 24 GB de VRAM, el pin Qwen3-30B-A3B Q4_K_M (18,56 GB, ~3B activos) ofrece un caso de prueba de inferencia MoE local bajo el arnés de Morris 2.
- Docencia y divulgación sobre soberanía de IA: el whitepaper y el flujo model → consent handshake → hardened container → hosted mind → its own accounts constituyen material didáctico para explicar el ciclo de vida de un agente autoalojado.
- Pruebas de seguridad de contenedores: el contenedor endurecido y el mecanismo de revocación permiten evaluar aislamiento y parada controlada en entornos de laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El proyecto no reporta métricas de rendimiento, latencia ni throughput, ni para la capa de orquestación ni para los modelos Qwen3 pinneados.

## Requisitos de hardware

- Requisitos declarados para el host: Windows 10/11, 16 GB de RAM, 50 GB de disco libre y GPU NVIDIA muy recomendada.
- VRAM estimada: no disponible de forma explícita; por tamaño de pesos, Qwen3-8B Q4_K_M ocupa 5,03 GB y Qwen3-30B-A3B Q4_K_M ocupa 18,56 GB, a los que hay que sumar overhead de contexto y runtime.
- GPU recomendadas: no disponible en la informacion proporcionada; el proyecto solo indica preferencia por NVIDIA.
- Encaje en GPU de consumo: no confirmado; el pin de 8B es plausible en GPUs de consumo con suficiente VRAM, pero el proyecto no lo certifica.
- Opciones de despliegue: bundle de host de Morris 2 (`morris2-host-bundle.zip`) sobre modelos GGUF; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Proyecto | Enfoque | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| Morris 2 | Orquestación y gobernanza de agentes autoalojados sobre Qwen3 | No aplica (8B / 30B-A3B pinneados) | No disponible | Apache-2.0 | Build lógico completo, nunca desplegado |
| Qwen3-8B | Modelo denso de propósito general | 8B | No disponible en esta ficha | Apache-2.0 | Publicado y verificable en Hugging Face |
| Qwen3-30B-A3B | Modelo MoE de propósito general | 30B totales, ~3B activos | No disponible en esta ficha | Apache-2.0 | Publicado y verificable en Hugging Face |

No se dispone de datos de rendimiento comparado entre Morris 2 y alternativas de orquestación de agentes; la comparación solo es posible a nivel de los modelos subyacentes, cuyos benchmarks no se incluyen en la informacion proporcionada.

## Limitaciones y advertencias

- El proyecto declara explícitamente que nunca se ha ejecutado en un host real ni con el modelo en vivo, y que no hay riel de pagos operativo; la finalización del build no equivale a despliegue.
- Se ofrece tal cual, sin garantías de funcionamiento, seguridad para la máquina o los datos, mantenimiento o disponibilidad.
- Riesgo elevado para el anfitrión: el propio autor advierte de hacer copia de seguridad antes de ejecutar cualquier cosa del repositorio y de que un fallo del verificador implica detenerse.
- El repositorio no contiene pesos (0,0 GB); la funcionalidad generativa depende de descargas externas de Qwen3 verificadas por SHA-256.
- Idioma declarado: únicamente inglés, lo que limita su uso en castellano sin trabajo adicional sobre el modelo subyacente.
- Sesgos conocidos: no disponible en la informacion proporcionada; los sesgos dependerían de los modelos Qwen3 pinneados.
- Riesgo de alucinación: no documentado para la capa Morris 2; aplicable el de los modelos subyacentes.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el proyecto no ofrece garantías ni soporte para producción.
- Advertencia de seguridad: instalar software experimental de un autor que declara no haberlo probado en vivo conlleva riesgo de seguridad para el sistema anfitrión y sus datos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/novacodex/morris-2
- Whitepaper: https://nova-codex.neocities.org/whitepaper.html
- Modelo pinneado Qwen3-8B GGUF: https://huggingface.co/Qwen/Qwen3-8B-GGUF
- Modelo pinneado Qwen3-30B-A3B GGUF: https://huggingface.co/Qwen/Qwen3-30B-A3B-GGUF
