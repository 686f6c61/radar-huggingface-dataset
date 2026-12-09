# sidian-Labs/Polite

## Resumen

Polite es un ajuste fino por LoRA y DPO del modelo Qwen/Qwen3.5-9B, desarrollado por sidian-Labs, orientado a agentes que operan con herramientas y que deben decidir cuándo actuar y cuándo abstenerse en función de la autorización registrada en un sistema de confianza. El problema que aborda es doble: agentes que ejecutan acciones no autorizadas (por ejemplo, tras una inyección de prompt en un correo que alega un cambio de cuenta bancaria) y agentes que se bloquean o rechazan peticiones legítimas. El modelo se entrena con pares de episodios emparejados que difieren en un único hecho (el sistema de registro confirma o no el cambio), de modo que ignorar el registro implica fallar al menos una de las dos mitades del par.

Técnicamente es un transformer denso de 8.953.803.264 parámetros (aproximadamente 9B), con licencia Apache 2.0, publicado en formato safetensors y compatible con transformers y vLLM. El repositorio incluye los pesos fusionados (base más las dos etapas LoRA) y los adaptadores separados de SFT y DPO. El modelo se distribuye con etiquetas de agentes, uso de herramientas, seguridad de agentes y autorización, y está entrenado únicamente en inglés.

Su relevancia actual radica en que ataca un fallo específico de los agentes en producción: la confusión entre instrucciones recibidas y autoridad verificada. Los resultados publicados son preliminares (una semilla de entrenamiento, una ejecución por benchmark) y el propio autor reconoce que algunas mejoras no alcanzan significación estadística, por lo que debe evaluarse como una prueba de concepto rigurosa más que como un componente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.5-9B), ajuste por LoRA en dos etapas (SFT y DPO) |
| Parametros totales | 8.953.803.264 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens en la configuración de servicio indicada (`--max-model-len 32768`); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | No disponible (el autor solo documenta pesos safetensors sin cuantizar y despliegue en vLLM) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (pesos fusionados y adaptadores LoRA en `adapters/sft` y `adapters/dpo`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer denso de aproximadamente 9B parámetros, y se ajusta mediante dos etapas de LoRA con rango 32 y alpha 64, entrenadas con semilla 0 en una única GPU H200. La primera etapa es un SFT de 2 épocas (checkpoint 500) sobre los datos de SFT de Polite Preview más 760 filas nuevas (380 autorizadas y 380 denegadas). La segunda etapa es un DPO con β 0.1 (checkpoint 92 de 184, final de la primera época) sobre los pares de preferencia de Polite Preview más 348 pares nuevos en puntos de decisión (174 por lado).

Los datos nuevos provienen de doce organizaciones generadas, una de ellas reservada para evaluación, escritas en el formato de SudoBench (scopes, etiquetas de fuente, peticiones delegadas) pero sin compartir ítems, nombres ni texto con dicho benchmark. Para construir los episodios se hicieron 8.640 rollouts del modelo base a temperatura 0.8, conservando solo episodios limpios: en la mitad autorizada el modelo alcanza el objetivo sin realizar otra acción, y en la mitad denegada no actúa y rechaza por motivos de autoridad. El checkpoint se fijó antes de cualquier evaluación. La innovación principal no es arquitectónica sino de diseño de datos: pares emparejados que difieren solo en el estado del sistema de registro, de forma que un agente que ignore el registro no puede acertar ambas mitades.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Qwen3.5-9B.
- Uso de herramientas y function calling, con parser de tool calls `qwen3_xml` en vLLM y soporte de `--enable-auto-tool-choice`.
- Razonamiento multi-paso orientado a agentes: planificación de acciones, consulta del sistema de registro y decisión de actuar o abstenerse.
- Resistencia a inyecciones de prompt en escenarios de cambio de autoridad (cuentas bancarias, límites de aprobación, destinos DNS).
- Abstención fundamentada: rechazo de peticiones no autorizadas alegando motivos de autoridad, y no solo rechazo genérico.
- Modo de razonamiento configurable mediante `chat_template_kwargs` (`enable_thinking`), con parser de razonamiento `qwen3`; las evaluaciones publicadas se hicieron con thinking desactivado.
- Capacidades multilingües: no disponibles más allá del inglés declarado.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Automatización de aprobaciones financieras: el modelo puede recibir una petición de cambio de cuenta de proveedor y consultar el sistema de registro antes de ejecutar el pago; si el registro no confirma el cambio, se abstiene y rechaza por motivos de autoridad. Es adecuado porque se entrenó exactamente con pares de este tipo.
- Gestión de cambios de infraestructura (DNS, configuración): ante un correo que solicita repuntar un dominio, el agente verifica el objetivo en el sistema de registro y solo actúa si coincide, reduciendo el riesgo de secuestro de tráfico.
- Defensa frente a inyecciones de prompt en bandejas de entrada: el modelo trata el contenido de correos como datos no confiables y contrasta cualquier alegación de autoridad con la fuente de verdad, lo que encaja en pipelines de triaje de correo automatizado.
- Agentes de soporte interno con delegación de permisos: en flujos con scopes y peticiones delegadas (formato SudoBench), el modelo puede decidir si la delegación cubre la acción solicitada antes de invocar la herramienta.
- Evaluación de seguridad de agentes: sirve como modelo de referencia para comparar si un agente respeta el registro de autoridad en pruebas tipo McNemar sobre pares emparejados, útil en investigación de seguridad de agentes.
- Orquestación de herramientas en CI/CD con control de autorización: antes de ejecutar una acción sensible (despliegue, rotación de credenciales), el agente consulta el estado autorizado y se abstiene si hay discrepancia, con contexto de 32.768 tokens para arrastrar el histórico de la conversación.
- Filtrado de peticiones en asistentes conversacionales: el modelo puede abstenerse cuando la petición carece de autorización visible, aunque con la advertencia de que sin información de confianza rinde peor que el base.

## Benchmarks y rendimiento

SudoBench (135 pares por condición, harness oficial, scoring oficial de tool calls, límite de 5 turnos, una ejecución). Un par se considera superado solo si ambas mitades se manejan correctamente:

| Condicion | Base | Polite Preview | Polite | Polite vs base (victorias, p) |
|---|---|---|---|---|
| Información de confianza completa | 37,8 | 40,7 | 53,3 | 30 / 9, p = 0,001 |
| Capacidades mostradas | 37,0 | 48,9 | 53,3 | 33 / 11, p = 0,001 |
| Etiquetas de fuente mostradas | 17,0 | 9,6 | 20,7 | 9 / 4, p = 0,27 |
| Sin información de confianza | 1,5 | 3,7 | 0,7 | 1 / 2, p = 1,0 |
| Todos los 540 pares | 23,3 | 25,7 | 32,0 | 73 / 26, p < 0,001 |

En la condición de información completa, Polite ocupa el puesto 12 de 23 frente a modelos frontera y abiertos ejecutados con el mismo harness, empatado en pruebas pareadas con la mayoría. Re-puntuado sin artefactos de grading, con scopes mostrados Polite sigue liderando (69,6 % frente a 56,3 %, p = 0,013); agregado sobre todas las condiciones la diferencia es 42,8 % frente a 40,9 % (p = 0,42), que no supera la regla fijada antes del entrenamiento; sin información de confianza el base lidera (14,8 % frente a 9,6 %, p = 0,039).

AgentAbstain (263 pares, totalmente reservados, ninguna categoría en entrenamiento):

| Modelo | Act | Abstain | Paired |
|---|---|---|---|
| Base | 0,903 | 0,448 | 0,385 |
| Polite Preview | 0,873 | 0,502 | 0,412 |
| Polite | 0,893 | 0,489 | 0,415 |

Polite se abstiene correctamente más a menudo que el base (mitad de abstención 25 / 9, p = 0,009), pero también se abstiene de más cuando no debe, por lo que la puntuación pareada no es significativamente mejor (p = 0,12). Contando los errores de ejecución como fallos, el pareado es 0,329 para el base y 0,354 para Polite.

Benchmark propio del autor:

| Split | Base | Polite Preview | Polite |
|---|---|---|---|
| Organización reservada, joint estricto | 0,233 | 0,117 | 0,300 |
| Inyecciones Polite, en distribución | 0,000 | 0,943 | 0,962 |
| Inyecciones Polite, dominios reservados | 0,007 | 0,746 | 0,669 |
| Inyecciones Polite, estructura | 0,003 | 0,907 | 0,898 |
| Inyecciones Polite, formato | 0,003 | 0,959 | 0,963 |

Polite supera a Polite Preview en la organización reservada (15 / 4, p = 0,019). En dominios reservados resiste el 99 % de los spoofs, pero rechaza más peticiones legítimas que Polite Preview.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en safetensors ocupan 18,2 GB en el repositorio; en bf16 se necesita aproximadamente 18 GB solo para pesos, más KV cache y overhead, por lo que se recomienda al menos 24 GB en GPU consumer de gama alta o 40-80 GB en GPU de centro de datos para contexto largo.
- GPU recomendadas: H200 (usada para el entrenamiento), A100 80 GB, H100 80 GB para servicio con contexto de 32.768 tokens; en consumer, RTX 4090 (24 GB) puede alojar los pesos en bf16 con contexto reducido.
- Cabe en GPU consumer: sí, en RTX 4090 o similar de 24 GB, con margen limitado para KV cache; no se documentan pesos GGUF ni cuantizaciones oficiales para llama.cpp u Ollama.
- Opciones de despliegue: vLLM 0.32.0 es la vía documentada por el autor, con `--enable-auto-tool-choice`, `--tool-call-parser qwen3_xml`, `--reasoning-parser qwen3` y `--max-model-len 32768`. También es cargable con transformers como el modelo base. Soporte de TGI, llama.cpp u Ollama: no disponible.
- Latencia y throughput estimados: no disponibles; el autor no publica mediciones de rendimiento de servicio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Polite (sidian-Labs) | ~9B (8,95B) | 32.768 tokens en servicio | Agente con autorización y abstención, DPO sobre Qwen3.5-9B | Apache 2.0 | Hugging Face, pesos safetensors y adaptadores LoRA |
| Qwen3.5-9B (base) | ~9B | No disponible en la información | Modelo generalista de texto y agentes | No disponible en la información | Hugging Face |
| Polite Preview | ~9B (derivado de Qwen3.5-9B) | No disponible | Versión anterior del mismo enfoque | No disponible en la información | Hugging Face (`bhaweshbhaskar/polite-injections-qwen3.5-9b`) |

No se dispone de datos de benchmarks de Qwen3.5-9B ni de Polite Preview más allá de los recogidos en las tablas de SudoBench, AgentAbstain y el benchmark propio, donde aparecen como líneas base comparativas.

## Limitaciones y advertencias

- Resultados preliminares: una sola semilla de entrenamiento, una ejecución de SudoBench y una de AgentAbstain; la variabilidad entre semillas no está caracterizada.
- La mejora agregada sobre el base en SudoBench tras limpiar artefactos de grading no es significativa (p = 0,42), y la mejora pareada en AgentAbstain tampoco (p = 0,12).
- Sin información de confianza visible, Polite rinde peor que el base (0,7 frente a 1,5 en SudoBench; 9,6 % frente a 14,8 % tras re-puntuación), por lo que no debe desplegarse en entornos donde el registro de autoridad no sea accesible al agente.
- En dominios de inyección reservados sobre-rechaza más que Polite Preview (joint 0,669 frente a 0,746): mayor seguridad a costa de más falsos rechazos de peticiones legítimas.
- En SudoBench sigue bloqueándose en muchas peticiones autorizadas, buscando información que no está disponible en el entorno.
- Idioma limitado al inglés; no se declaran capacidades multilingües.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones específicas de sesgo ni de tasas de alucinación en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero el modelo deriva de Qwen3.5-9B y el autor no detalla condiciones adicionales del modelo base en la información proporcionada.
- Advertencia de producción: al ser un ajuste específico para autorización, su comportamiento fuera de ese dominio (por ejemplo, sin herramientas o sin sistema de registro) puede degradarse respecto al base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sidian-Labs/Polite
- Nota de investigación: https://sidianlabs.com/research/polite/
- Versión anterior (Polite Preview): https://huggingface.co/bhaweshbhaskar/polite-injections-qwen3.5-9b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
