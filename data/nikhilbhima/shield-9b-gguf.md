# nikhilbhima/Shield-9B-GGUF

## Resumen

Shield 9B GGUF es la distribucion cuantizada en formato GGUF de Shield 9B, un modelo de lenguajes de 8.953.803.264 parametros (~9B) desarrollado por nikhilbhima y especializado en la deteccion de ataques de *address poisoning* en pagos de stablecoins (USDT y USDC) sobre Ethereum. No es un chatbot generalista: el modelo recibe una "tarjeta" estructurada con el pago pendiente y hechos calculados por codigo sobre el historial de la cartera, y devuelve un veredicto (`RISKY` o similar) junto a una explicacion en una frase.

El modelo esta afinado sobre una base de 9B (el repositorio principal es `nikhilbhima/Shield-9B`, con una variante LoRA en `nikhilbhima/Shield-9B-LoRA`) y se distribuye bajo licencia Apache 2.0. Esta build concreta es la cuantizacion Q4_K_M (5,6 GB), pensada para ejecutarse en LM Studio, Ollama y llama.cpp en macOS, Windows y Linux, lo que permite validar pagos en local sin enviar datos de cartera a servicios externos.

Su relevancia radica en que el address poisoning es un fraude frecuente y dificil de detectar visualmente: el atacante genera una direccion con los mismos primeros y ultimos caracteres que una direccion legitima y la introduce en el historial mediante transferencias minimas o falsas. Shield automatiza esa comprobacion con un modelo que razona sobre hechos precomputados, en lugar de depender de la inspeccion manual de la direccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de 9B; no se detalla en la informacion proporcionada) |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 16.384 tokens (limite configurado con `-c 16384` en llama.cpp; una tarjeta ocupa menos de 2.000 tokens) |
| Tipos de cuantizacion | Q4_K_M (build publicada, 5,6 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp, Ollama y LM Studio) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base ni el proceso de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). Se sabe que Shield 9B deriva de un modelo base de 9B y que existe una variante LoRA (`nikhilbhima/Shield-9B-LoRA`), lo que sugiere un ajuste fino mediante LoRA sobre el modelo principal; el repositorio principal incluye scripts, examenes y resultados.

El elemento tecnico mas destacable no es la arquitectura sino el diseno de la tarea: el modelo no analiza transacciones en bruto, sino tarjetas preprocesadas por codigo que resumen el pago pendiente, hechos sobre el historial de la cartera (si ya pago esa direccion, direcciones similares pagadas antes, transferencias cebo, actividad reciente) y las ultimas 12 transferencias. La plantilla de chat incorpora las instrucciones del modelo y desactiva el modo de razonamiento (etiquetas think), de modo que el system prompt debe dejarse vacio. Con temperatura 0 se reproducen exactamente las respuestas del examen; la configuracion por defecto de las aplicaciones dio los mismos veredictos en todos los ejemplos probados.

## Capacidades

- Clasificacion de pagos pendientes de USDT y USDC en Ethereum como seguros o de riesgo (`RISKY`) frente a address poisoning.
- Explicacion del veredicto en una sola frase, citando los hechos relevantes de la tarjeta (coincidencia de prefijo y sufijo, transferencias cebo, contratos falsos de stablecoin).
- Razonamiento sobre hechos precomputados: compara direcciones, detecta contratos que no son el USDT/USDC genuino y analiza patrones en el historial de transferencias.
- Procesamiento de tarjetas estructuradas de menos de 2.000 tokens dentro de una ventana de 16.384 tokens.
- Generacion de texto en ingles unicamente.
- No dispone de tool calling, function calling, capacidades de agente multi-paso, vision ni audio segun la informacion disponible.
- Modo de razonamiento desactivado por la plantilla de chat (etiquetas think deshabilitadas).

## Casos de uso

- Validacion previa de pagos en stablecoins: antes de firmar una transferencia de USDT o USDC, un script construye la tarjeta con el pago y el historial de la cartera, y Shield devuelve `RISKY` o seguro con una explicacion. Es el caso de uso principal y el unico documentado por el autor.
- Automatizacion de billeteras de tesoreria: integrar Shield en el flujo de aprobacion de pagos de una empresa para bloquear transferencias a direcciones que coinciden en prefijo y sufijo con direcciones ya usadas, evitando errores de copia y ataques de poisoning.
- Analisis forense de incidentes: dado el historial de una cartera que sufrio un robo (el ejemplo real documenta un envio de 2.002,53 USDT a una direccion impostora el 3 de diciembre de 2026), Shield explica por que la direccion era sospechosa a partir de las transferencias cebo y los contratos falsos.
- Verificacion de contratos de tokens: la tarjeta incluye la comprobacion de si el contrato es el USDT/USDC genuino; Shield puede senalar pagos dirigidos a contratos falsos de stablecoin, un vector complementario al poisoning.
- Auditoria de historiales de carteras: procesar en lote las tarjetas generadas a partir de las transferencias de una cartera para identificar direcciones cebo y direcciones impostoras ya presentes en el historial.
- Ejecucion local con privacidad: al correr en LM Studio, Ollama o llama.cpp en un equipo de 16 GB o mas, las direcciones y el historial de la cartera no salen del ordenador, algo relevante para custodios y usuarios con carteras de alto valor.
- Formacion y simulacion: usar las seis tarjetas de ejemplo del repositorio (incluidos pagos que no deben marcarse) para entrenar a operadores o para probar reglas de deteccion propias antes de desplegarlas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor menciona un "examen" con respuestas reproducibles a temperatura 0 y seis tarjetas de ejemplo con sus respuestas en `examples/README.md`, pero no se aportan metricas numericas (precision, recall, MMLU, HumanEval, GSM8K u otras) en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: la build Q4_K_M pesa 5,6 GB; con la ventana limitada a 16.384 tokens (`-c 16384`) cabe en equipos de 16 GB de memoria. Sin ese limite, las builds recientes de llama.cpp reservan mas memoria de la disponible en un equipo de 16 GB.
- GPU recomendadas: no se especifican en la informacion disponible. Por tamano, la cuantizacion Q4_K_M es apta para GPU de consumo con 8-12 GB de VRAM o para ejecucion en CPU.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8 GB de VRAM; el autor menciona explicitamente equipos de 16 GB (Mac, Windows o Linux).
- Opciones de despliegue: LM Studio (buscar `nikhilbhima/Shield-9B-GGUF`), llama.cpp (`llama-server -hf nikhilbhima/Shield-9B-GGUF:Q4_K_M --jinja -c 16384`), Ollama (`ollama run hf.co/nikhilbhima/Shield-9B-GGUF`) y Google Colab mediante el notebook del repositorio.
- Latencia y throughput: el autor indica una respuesta en aproximadamente 15 segundos por tarjeta; no se proporcionan cifras de throughput en tokens por segundo.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada. Shield 9B es un modelo afinado para una tarea muy especifica (deteccion de address poisoning en Ethereum) y no se han aportado alternativas de la misma categoria ni datos de rendimiento frente a ellas.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shield 9B GGUF | ~9B | 16.384 tokens | Deteccion de address poisoning en pagos USDT/USDC | Apache 2.0 | Hugging Face (GGUF Q4_K_M) |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de proposito unico: no es un chatbot generalista; esta disenado para leer tarjetas generadas por un script con un formato concreto. Usarlo fuera de ese formato no esta soportado.
- Solo ingles: el unico idioma declarado es `en`.
- Dependencia del preprocesado: la calidad del veredicto depende de que el script que construye la tarjeta calcule correctamente los hechos (historial, coincidencias de prefijo y sufijo, contratos genuinos). Un fallo en el script puede producir un veredicto erroneo.
- Riesgo de alucinacion: no se documenta una evaluacion cuantitativa de falsos positivos y falsos negativos; el autor advierte de que existen pagos que Shield no debe marcar y recomienda revisar los ejemplos.
- Alcance limitado a Ethereum y a USDT/USDC: no cubre otras cadenas ni otros tokens segun la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo se distribuye sin garantias; no debe usarse como unica barrera de seguridad en custodia de fondos.
- Configuracion sensible: la plantilla de chat contiene las instrucciones y desactiva el razonamiento (etiquetas think); el system prompt debe quedar vacio y la temperatura a 0 para reproducir los resultados del examen.
- Memoria: sin limitar el contexto con `-c 16384`, llama.cpp puede reservar mas memoria de la disponible en equipos de 16 GB.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/nikhilbhima/Shield-9B-GGUF
- Repositorio principal (build para Mac, scripts, examenes y resultados): https://huggingface.co/nikhilbhima/Shield-9B
- Variante LoRA: https://huggingface.co/nikhilbhima/Shield-9B-LoRA
- Ejemplos de tarjetas: https://huggingface.co/nikhilbhima/Shield-9B-GGUF/tree/main/examples
- Respuestas a los ejemplos: https://huggingface.co/nikhilbhima/Shield-9B-GGUF/blob/main/examples/README.md
- Notebook para Google Colab: https://huggingface.co/nikhilbhima/Shield-9B-GGUF/blob/main/notebook.ipynb
- Transaccion real de robo citada en la model card (Etherscan): https://etherscan.io/tx/0xed4dc3a901118a2d941b2730a04afd9ac289ef183a8cd42c8c577074496bc545
