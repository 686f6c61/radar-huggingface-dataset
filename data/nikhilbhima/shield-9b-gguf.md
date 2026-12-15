# nikhilbhima/Shield-9B-GGUF

## Resumen

Shield 9B GGUF es la distribución cuantizada en formato GGUF del modelo Shield 9B, desarrollado por nikhilbhima. Se trata de un modelo especializado en la detección de ataques de *address poisoning* (envenenamiento de direcciones) en transferencias de stablecoins USDT y USDC sobre la red Ethereum. El modelo no es un chatbot generalista: recibe una "ficha" estructurada con los datos de un pago pendiente y el historial de transferencias de la wallet, y devuelve un veredicto (por ejemplo, RISKY) acompañado de una explicación en una sola frase.

El modelo cuenta con aproximadamente 8.953 millones de parámetros (8,95 B) y está afinado sobre el modelo base nikhilbhima/Shield-9B. Esta versión GGUF, con cuantización Q4_K_M y un tamaño de repositorio de 5,6 GB, está pensada para ejecutarse localmente en LM Studio, Ollama y llama.cpp en macOS, Windows o Linux. Su relevancia radica en que aborda un vector de fraude concreto y creciente en el ecosistema DeFi: los estafadores generan direcciones que comparten los primeros y últimos caracteres con direcciones legítimas y las "siembran" en el historial mediante transferencias falsas o de importe mínimo para que la víctima las copie en un pago futuro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 8.953.803.264 (aproximadamente 8,95 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (5,6 GB); otras builds en repos separados |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp, Ollama y LM Studio) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base nikhilbhima/Shield-9B (no se indica si es un transformer denso, ni la familia de la que deriva, ni la longitud de contexto nativa). Tampoco se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. Lo único documentado es la relación con el modelo base y que esta build es una cuantización Q4_K_M del mismo.

Una innovación operativa destacable es el uso de un *chat template* que incorpora las instrucciones del modelo y desactiva el modo de razonamiento (etiquetas think), de modo que el usuario debe dejar el system prompt vacío y mantener los ajustes por defecto. Con temperatura 0 se reproducen exactamente las respuestas del examen de evaluación. El flujo de trabajo está diseñado para que un script externo (check_payment.py) lea los últimos 60 días de transferencias de tokens desde nodos públicos de Ethereum, construya la ficha y la envíe al modelo; el modelo solo lee datos de cadena y nunca firma transacciones.

## Capacidades

- Clasificación de pagos pendientes de USDT y USDC en Ethereum como seguros o de riesgo (veredicto RISKY, entre otros).
- Detección de address poisoning mediante el análisis de coincidencias de prefijo y sufijo entre la dirección beneficiaria y direcciones previamente pagadas por la wallet.
- Identificación de transferencias "cebo" (bait-like transfers) de importe mínimo enviadas desde direcciones sospechosas.
- Verificación de si el contrato del token es el contrato genuino de USDT o USDC, detectando tokens falsos con nombres que imitan al original.
- Generación de una explicación en una sola frase que justifica el veredicto.
- Procesamiento de fichas estructuradas con datos de pago, hechos calculados por código e historial de transferencias recientes (últimas 12 en los ejemplos).
- No soporta tool calling, ni razonamiento multi-paso, ni capacidades de visión, audio o agentes; el modelo está diseñado para una tarea acotada de clasificación y explicación.
- Soporte multilingüe limitado al inglés.

## Casos de uso

- Protección de tesorerías DAO: antes de ejecutar una transferencia de USDC o USDT, un script construye la ficha con el historial de la wallet y Shield devuelve un veredicto que bloquea o alerta sobre direcciones envenenadas. Es adecuado porque el modelo analiza patrones de coincidencia de prefijo y sufijo que un humano pasa por alto al copiar direcciones.
- Integración en wallets de criptomonedas: la wallet podría invocar Shield de forma local antes de firmar un pago, mostrando al usuario una advertencia y una explicación en una frase. La ejecución local con GGUF evita enviar datos de la wallet a servicios externos.
- Auditoría forense de incidentes: tras un robo, el equipo de seguridad puede alimentar al modelo con el historial de la víctima para obtener una explicación estructurada del vector de ataque y documentar el caso.
- Formación y concienciación: el modelo sirve para generar explicaciones claras de casos reales de address poisoning (la model card incluye un robo real de 2.002,53 USDT del 3 de diciembre de 2026), útiles en materiales educativos.
- Automatización de alertas en plataformas de exchange o custodios: un pipeline puede prefiltrar pagos salientes y escalar solo los marcados como RISKY, reduciendo la carga de revisión manual.
- Investigación en seguridad blockchain: el modelo y sus scripts permiten reproducir experimentos sobre detección de fraude con datos reales de Ethereum, sin necesidad de infraestructura de GPU de gran escala gracias a la cuantización Q4_K_M.
- Verificación en entornos con requisitos de privacidad: al ejecutarse en LM Studio, Ollama o llama.cpp en un portátil, el beneficiario y el importe permanecen en la máquina local, mientras que los nodos públicos solo ven qué wallet se consultó.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona un "examen" (exam) con seis fichas reales cuyas respuestas se reproducen exactamente con temperatura 0, pero no se proporcionan métricas cuantitativas (precisión, recall, F1) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: la build Q4_K_M ocupa 5,6 GB en disco; se estima un consumo de VRAM en torno a 5-7 GB según el backend y la longitud de contexto configurada (estimación orientativa, no confirmada en la model card).
- GPU recomendadas: no se especifican en la documentación. Por tamaño, el modelo cabe en GPUs de consumo con 8 GB o más de VRAM (por ejemplo, RTX 3060 Ti, RTX 4060, RTX 4070) y en GPUs de datacenter como A100 o H100 sin problema.
- Cabe en consumer GPU: sí, en tarjetas con al menos 8 GB de VRAM; también puede ejecutarse en CPU mediante llama.cpp.
- Opciones de despliegue: LM Studio, Ollama (con `ollama run hf.co/nikhilbhima/Shield-9B-GGUF`), llama.cpp (`llama-server -hf nikhilbhima/Shield-9B-GGUF:Q4_K_M --jinja`) y Google Colab mediante el notebook incluido.
- Latencia y throughput estimados: la model card indica que Shield responde en aproximadamente 15 segundos en el ejemplo de prueba, sin especificar el hardware empleado.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Shield 9B es un modelo de nicho especializado en address poisoning sobre Ethereum, y no se han documentado alternativas de la misma categoría en la información disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shield 9B GGUF | 8,95 B | no disponible | no disponible | Apache 2.0 | Hugging Face (GGUF) |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos, pero el modelo está entrenado únicamente en inglés y para el dominio concreto de pagos USDT/USDC en Ethereum.
- Riesgo de alucinación: el modelo genera una explicación en una frase; no se han publicado métricas de fiabilidad que cuantifiquen falsos positivos o falsos negativos. La model card advierte de que no es un chatbot y que debe recibir fichas generadas por código.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada; el soporte se limita al inglés. No se indica comportamiento con fichas más largas que las de los ejemplos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y los scripts asociados deben revisarse por separado.
- Caveats para producción: el modelo solo lee datos de cadena y nunca firma transacciones; la precisión depende de la calidad de la ficha construida por el script. Los nodos públicos consultados ven qué wallet se consultó, aunque el beneficiario y el importe permanecen en local. Se recomienda dejar el system prompt vacío y usar temperatura 0 para reproducir las respuestas del examen; la model card indica que los ajustes por defecto de las aplicaciones dieron los mismos veredictos en sus pruebas, pero no se detalla la variabilidad fuera de ese conjunto.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/nikhilbhima/Shield-9B-GGUF
- Repositorio principal (Shield 9B): https://huggingface.co/nikhilbhima/Shield-9B
- Repositorio LoRA: https://huggingface.co/nikhilbhima/Shield-9B-LoRA
- Ejemplos de fichas: https://huggingface.co/nikhilbhima/Shield-9B-GGUF/tree/main/examples
- Respuestas de los ejemplos: https://huggingface.co/nikhilbhima/Shield-9B-GGUF/blob/main/examples/README.md
- Notebook de Colab: https://huggingface.co/nikhilbhima/Shield-9B-GGUF/blob/main/notebook.ipynb
- Transacción real de robo en Etherscan: https://etherscan.io/tx/0xed4dc3a901118a2d941b2730a04afd9ac289ef183a8cd42c8c577074496bc545
