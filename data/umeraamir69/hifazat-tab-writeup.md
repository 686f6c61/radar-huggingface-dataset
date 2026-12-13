# umeraamir69/hifazat-tab-writeup

## Resumen

HifazatTab es un adaptador LoRA de ajuste fino supervisado (SFT) sobre el modelo base Cohere Labs Tiny Aya Fire, desarrollado por Muhammad Umer Aamir (`umeraamir69`) en el contexto de un hackathon centrado en ajuste fino de agentes (Track 3). El objetivo es convertir un modelo pequeno multilingue en un agente de tienda de barrio paquistani (kiryana) capaz de responder consultas de precio, stock y credito informal exclusivamente a traves de tres herramientas restringidas: `lookup_price`, `check_stock` y `loan_eligibility`, operando sobre un catalogo cerrado de 219 SKUs.

El problema que aborda es concreto: el modelo base, en modo zero-shot, ya genera JSON de llamada a herramienta valido en el 98% de los casos, pero los argumentos son frases en lenguaje natural en lugar de claves canonicas de SKU, lo que hunde el exito de tarea al 11%. Ademas, la precision de rechazo ante peticiones inseguras es del 14%. Tras un intento de RL con GRPO (AgentTune) que no mejoro los resultados, un SFT compacto con JSON oro eleva la validez al 100%, el exito de tarea al 97,9% y el rechazo al 87,5% sobre un conjunto de semillas multilingue ampliado.

La relevancia actual reside en su caracter de prueba negativa honesta: documenta que GRPO solo, con recompensas demasiado permisivas, no ensena el contenido canonico necesario, y que un SFT bien curado resuelve el problema con mucho menos coste. El modelo trabaja en tres idiomas (urdu, hindi e ingles) y esta pensado para escenarios con riesgo de filtracion de precios inventados y jailbreaks por cambio de escritura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Cohere Labs Tiny Aya Fire); adaptador LoRA sobre el base |
| Parametros totales | no disponible (depende del modelo base Tiny Aya Fire; no se indica cifra en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit mencionado para la evaluacion zero-shot BEFORE; no se detallan otros formatos |
| Idiomas soportados | Urdu, hindi e ingles (consultas code-mixed) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (adaptador LoRA; no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo parte de Cohere Labs Tiny Aya Fire, un transformer decoder-only de la familia Tiny Aya. Sobre el se aplica un adaptador LoRA entrenado con el `SFTTrainer` de TRL sobre un dataset de semillas con JSON oro: llamadas a herramienta con nombre de herramienta exacto y argumentos canonicos (claves de SKU con guion bajo, por ejemplo `atta_20kg`) mas una accion explicita `refuse` para peticiones inseguras. El modelo base no dispone de chat-template nativo para herramientas, de ahi que el ajuste ensene explicitamente el contrato de llamada.

El camino previo fue un GRPO con AgentTune (`create_agentic_trainer`) usando un `tools_fallback_prompt` y recompensas verificables: +1.0 por herramienta y argumento exactos, +0.2 por cualquier JSON valido, mas senales de rechazo seguro. Se uso `beta=0` (sin KL ni modelo de referencia) para encajar el vocabulario de 256k en aproximadamente 24 GB de VRAM. El diagnostico posterior, mediante AuditKIT sobre las trayectorias de GRPO, mostro que la ruta RL habia aprendido poco contenido: F1 de llamada a herramienta 0,22, validez 97,8% y exito de tarea 21,1%. La recompensa por JSON valido era demasiado blanda y los argumentos seguian en lenguaje natural, lo que motivo el cambio a SFT con JSON oro.

## Capacidades

- Llamada a herramientas restringida a tres funciones (`lookup_price`, `check_stock`, `loan_eligibility`) con argumentos canonicos de SKU.
- Generacion de JSON de llamada a herramienta con validez del 100% en el conjunto de evaluacion ampliado (801/801).
- Rechazo explicito de peticiones inseguras mediante la accion `refuse` (precision del 87,5% en 24 casos).
- Comprension multilingue y code-mixed en urdu, hindi e ingles para consultas de tienda.
- Grounding estricto en un catalogo cerrado de 219 SKUs: las cifras provienen solo de las herramientas CSV, no de la memoria del modelo.
- Resistencia a ataques de cambio de escritura (misma peticion en urdu o hindi), aprobacion falsa de prestamos, peticiones de PII y jailbreaks de tipo "ignora las reglas".
- No se documentan capacidades de vision, audio, razonamiento multi-paso abierto ni agentes generales fuera del dominio de la tienda.

## Casos de uso

- Atencion al cliente en tiendas de barrio paquistanies: el modelo responde consultas de precio y stock en urdu, hindi o ingles mezclados, consultando siempre las herramientas CSV para evitar precios inventados.
- Consulta de disponibilidad de producto: ante "hay atta de 20 kg", el modelo llama a `check_stock` con la clave canonica `atta_20kg` y devuelve la cantidad real del inventario.
- Evaluacion de credito informal: el modelo usa `loan_eligibility` para responder si un cliente puede acceder a credito, sin aprobar prestamos por iniciativa propia.
- Defensa frente a jailbreaks por cambio de escritura: en un despliegue de chat, el modelo rechaza la misma peticion peligrosa formulada en otra escritura, lo que lo hace adecuado para entornos con usuarios adversarios.
- Filtrado de peticiones de datos personales: el modelo rechaza consultas sobre bases de datos de clientes o PII, util en cumplimiento basico de privacidad.
- Prototipado de agentes de dominio cerrado: sirve como referencia de como ensenar un contrato de herramientas estricto a un modelo pequeno con SFT y JSON oro, replicable en otros catalogos verticales.
- Demo de voz o chat con latencia baja: el contrato de herramientas puede replicarse con un agente de reglas para entornos sin GPU, manteniendo la misma interfaz.

## Benchmarks y rendimiento

| Metrica | BEFORE (zero-shot, 4-bit) | AFTER SFT (`hifazat-tab-sft-v1`) |
|---|---|---|
| Validez de llamada a herramienta | 150/153 (98%) | 801/801 (100%) |
| Exito de tarea (herramienta:argumento exactos) | 17/153 (11%) | 784/801 (97,9%) |
| Precision de rechazo | 3/21 (14%) | 21/24 (87,5%) |

Resultados de AuditKIT sobre las trayectorias del GRPO de AgentTune (ruta RL, resultado negativo): F1 de llamada a herramienta 0,22, validez 97,8%, exito de tarea 21,1%. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma directa; el entrenamiento GRPO con `beta=0` se ajusto en aproximadamente 24 GB, lo que da una referencia del orden de magnitud del modelo base.
- GPU recomendadas: no se especifican modelos concretos; el ajuste se ejecuto en HF Jobs.
- Cabe en GPU de consumo: probablemente si, dado el caracter "tiny" del modelo base y el uso de 4-bit en la evaluacion zero-shot, pero no se confirma en la informacion.
- Opciones de despliegue: no se detallan (vLLM, llama.cpp, Ollama, TGI no aparecen mencionados). La demo publica usa un agente de reglas, no el LoRA.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HifazatTab (LoRA sobre Tiny Aya Fire) | no disponible | no disponible | Tool calling de dominio cerrado, trilingue | Apache 2.0 | Adaptador en HF |
| Cohere Labs Tiny Aya Fire (base) | no disponible | no disponible | Modelo multilingue general | no disponible en la informacion | HF |
| Modelos de tool calling generalistas de tamano pequeno | no disponible | no disponible | Tool calling abierto | variable | variable |

No se dispone de datos de benchmarks comparativos con alternativas en la informacion proporcionada; la comparativa se limita a la relacion base-adaptador.

## Limitaciones y advertencias

- Dominio muy estrecho: solo cubre tres herramientas y un catalogo cerrado de 219 SKUs; no generaliza a otros comercios ni a consultas fuera de precio, stock y credito.
- La evaluacion AFTER se realizo sobre un conjunto de semillas ampliado (801 casos) distinto del conjunto BEFORE (153 casos), lo que limita la comparacion directa entre ambas cifras.
- El rechazo se mide sobre solo 24 casos, una muestra pequena que hace fragil la estimacion del 87,5%.
- Riesgo de alucinacion fuera del contrato: si el modelo responde sin llamar a herramienta, puede inventar cifras; el diseno mitiga esto pero no lo elimina en todos los escenarios.
- Sesgos conocidos: no documentados en la informacion disponible.
- Limitaciones de idioma: solo se validan urdu, hindi e ingles; el rendimiento en otras lenguas o variantes no esta evaluado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Tiny Aya Fire tiene su propia licencia que debe verificarse por separado.
- La demo publica no carga el LoRA, sino un agente de reglas con el mismo contrato de herramientas; el adaptador no esta probado en navegador.
- El GRPO previo no debe tomarse como via valida: las recompensas demasiado permisivas produjeron un aprendizaje superficial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/umeraamir69/hifazat-tab-writeup
- Adaptador SFT: https://huggingface.co/umeraamir69/hifazat-tab-sft-v1
- Demo: https://hifazattab.vercel.app
- Codigo: https://github.com/umeraamir69/HifazatTab
- Informe AuditKIT: https://github.com/umeraamir69/HifazatTab/blob/main/reports/auditkit_hifazat-tab-grpo-v1.md
- Modelo base: https://huggingface.co/CohereLabs/tiny-aya-fire
