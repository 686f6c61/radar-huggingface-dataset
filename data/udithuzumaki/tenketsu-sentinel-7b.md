# udithuzumaki/Tenketsu-Sentinel-7B

## Resumen

Tenketsu Sentinel 7B es un ajuste fino mediante LoRA del modelo DeepHat/DeepHat-V1-7B (a su vez basado en Qwen2.5-Coder-7B), desarrollado por K Udith (Tenketsu Systems, Hyderabad, India). El modelo está especializado en triaje defensivo de alertas de seguridad: recibe una alerta local del ordenador del usuario (puertos abiertos, inicios de sesión fallidos, detecciones de antivirus, procesos sospechosos, descargas) y devuelve un veredicto JSON corto y accionable para usuarios no expertos.

El modelo se distribuye únicamente en formato GGUF con cuantización Q4_K_M, con un tamaño de repositorio de 4,7 GB y 7.615.616.512 parámetros. Su propósito declarado es exclusivamente defensivo: nunca sugiere contraatacar y, en el contexto de India, deriva la denuncia a cybercrime.gov.in o al 1930. Es relevante ahora por su enfoque práctico en triaje automatizado de alertas domésticas, aunque su escaso uso publicado (0 descargas, 0 likes) y sus limitaciones documentadas lo sitúan como una herramienta experimental más que como una solución de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2, derivado de Qwen2.5-Coder-7B vía DeepHat-V1-7B) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un ajuste fino LoRA de DeepHat/DeepHat-V1-7B, que a su vez desciende de Qwen2.5-Coder-7B. Tras el ajuste, los pesos se fusionaron y se cuantizaron a Q4_K_M en formato GGUF. No se ha entrenado desde cero. La model card no especifica el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación principal no es arquitectónica sino funcional: el modelo está condicionado para emitir un esquema JSON fijo con los campos `verdict` (real_attack, suspicious o likely_safe), `confidence` (0-100), `why`, `do_now`, `block_ip` y `explain`. El autor documenta una evaluación honesta sobre 36 alertas escritas a mano que nunca vieron entrenamiento, con 29/36 veredictos correctos (81%), 33/36 `block_ip` correctos y 36/36 JSON válidos.

## Capacidades

- Generación de texto en inglés orientada a triaje de alertas de seguridad.
- Clasificación de alertas en tres categorías: ataque real, sospechoso o probablemente seguro.
- Generación de salida JSON estructurada y validada (36/36 en la evaluación del autor).
- Identificación de IP pública atacante para bloqueo (`block_ip`), con regla de no bloquear IPs privadas.
- Recomendaciones accionables para usuarios no expertos (`do_now`, `explain`).
- Enfoque exclusivamente defensivo: no sugiere contraataques.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Triaje doméstico de alertas de seguridad: el modelo recibe una alerta local (por ejemplo, 400 inicios de sesión RDP fallidos en 5 minutos desde una IP pública) y devuelve un veredicto JSON con pasos a seguir, adecuado para usuarios sin conocimientos técnicos.
- Integración en herramientas de escritorio: al estar en GGUF Q4_K_M, puede ejecutarse localmente con Ollama y procesar alertas del propio ordenador sin enviar datos a la nube.
- Filtrado previo en pipelines de detección: clasificar alertas como real_attack, suspicious o likely_safe antes de escalarlas a un analista humano, reduciendo el volumen de revisión manual.
- Extracción de IPs atacantes: el campo `block_ip` permite alimentar reglas de firewall o listas de bloqueo automáticas, siempre que se aplique una regla adicional que excluya rangos privados.
- Generación de explicaciones para usuarios finales: el campo `explain` produce 1-3 frases sencillas que pueden mostrarse en una interfaz de aviso.
- Educación y concienciación: el modelo puede usarse en entornos de formación para explicar por qué una alerta concreta es sospechosa o benigna.
- Prototipado de asistentes de seguridad personal: gracias a la licencia Apache-2.0 y al formato GGUF, es fácil de integrar en pruebas de concepto locales.

## Benchmarks y rendimiento

Evaluación del autor sobre 36 alertas escritas a mano no vistas en entrenamiento:

| Comprobacion | Resultado |
|---|---|
| Veredicto correcto | 29 / 36 (81%) |
| `block_ip` correcto | 33 / 36 |
| JSON valido | 36 / 36 |
| Bloqueo de IP privada/domestica (deberia ser 0) | 2 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4-5 GB con la cuantización Q4_K_M incluida en el repositorio (tamaño del repo: 4,7 GB).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM; tarjetas consumer como RTX 3060, RTX 4060, RTX 4070 o superiores son suficientes.
- Cabe en GPU consumer: sí, en modelos con 8 GB o más de VRAM; también puede ejecutarse en CPU con llama.cpp u Ollama, a menor velocidad.
- Opciones de despliegue: Ollama (documentado en la model card con `ollama create` y `ollama run`), llama.cpp y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tenketsu Sentinel 7B | 7,6B | no disponible | Triaje defensivo de alertas | Apache-2.0 | GGUF en HF |
| DeepHat/DeepHat-V1-7B (base) | 7B (aprox.) | no disponible | Seguridad general | no disponible en la informacion | HF |
| Qwen2.5-Coder-7B (raiz) | 7B (aprox.) | no disponible en la informacion | Codigo y texto general | no disponible en la informacion | HF |

No se dispone de datos comparativos de rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Sesgo de sobrecautela: el autor documenta falsos positivos en aplicaciones legítimas (Zoom oficial, Google Drive, una app de proveedor, Discord RPC) y en una aplicación no deseada ya eliminada.
- Riesgo de bloqueo de IPs privadas: en 2 de 36 casos propuso bloquear una IP de red doméstica; el producto del autor añade una regla dura para evitarlo, pero el modelo por sí solo no la garantiza.
- Riesgo de alucinación: no se documenta específicamente, pero al ser un modelo de 7B cuantizado a Q4_K_M y con evaluación limitada a 36 casos, la fiabilidad fuera de ese dominio es incierta.
- Limitación de idioma: solo inglés; no soporta castellano ni otros idiomas.
- Longitud de contexto no documentada, lo que dificulta planificar casos con alertas extensas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base y sus condiciones deben verificarse por separado.
- Advertencia explícita del autor: tratar Sentinel como ayuda para triaje, no como sustituto de un antivirus real ni de un profesional de seguridad.
- Escasa validación externa: 0 descargas y 0 likes en el Hub en el momento de la consulta; la evaluación es únicamente la del autor.
- Contexto geográfico: las recomendaciones de denuncia están orientadas a India (cybercrime.gov.in, 1930).

## Enlaces

- Hugging Face: https://huggingface.co/udithuzumaki/Tenketsu-Sentinel-7B
- Modelo base: https://huggingface.co/DeepHat/DeepHat-V1-7B
