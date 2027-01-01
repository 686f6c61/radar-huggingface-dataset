# Thox-ai/Thox-Mira

## Resumen
Thox-Mira es una configuracion de persona digital ("digital human") publicada por THOX.ai sobre los pesos upstream de Qwen/Qwen3-4B. No es un modelo entrenado por THOX: el repositorio contiene el empaquetado (Modelfile, manifiesto y un "Knowledge Pack v0.1") y capa un perfil de sistema que define el rol de Mira, una persona sintetica especializada en trabajo de conocimiento, recuperacion de informacion y runbooks. Los pesos son byte a byte identicos al base Qwen3-4B (SHA256 de fichero `3e4cb14174460404…`, 2,50 GB en Q4_K_M).

La relevancia practica esta en el despliegue local: se distribuye como GGUF para llama.cpp/Ollama y esta orientado a ejecucion on-device en dispositivos THOX (ThoxMini, Allwinner A733 con 12 GB de RAM), con ventana de 16.384 tokens, licencia Apache-2.0 y solo ingles. El autor reporta resultados del "THOX standard evaluation" (GSM8K 88,0%, MATH L1-4 75,3%, ARC-C 88,7% y 29,5% de exactitud en llamadas a herramientas) medidos una sola vez sobre el modelo publicado en Ollama.

El modelo comparte pesos con Thox-ai/thoxagent-core-4b; la diferencia entre ambos repositorios es el nombre, el prompt de sistema y los ajustes. THOX declara explicitamente que las afirmaciones de la version anterior de la model card no se re-midieron para esta pagina.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-4B; derivado de Qwen/Qwen3-4B) |
| Parametros totales | 4B (según el nombre del base Qwen/Qwen3-4B; no detallado en la card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 16.384 tokens (configuracion de dispositivo THOX); contexto nativo del base no indicado |
| Tipos de cuantizacion | Q4_K_M (GGUF); unico tamano publicado |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (para llama.cpp y Ollama); repositorio Hugging Face de empaquetado |
| Tamano de fichero | 2.497.280.480 B (2,50 GB) en Q4_K_M |
| Modelo base | Qwen/Qwen3-4B (finetune/derivado segun tags; THOX declara pesos byte-identicos al base) |
| Modo de razonamiento | Thinking mode activado durante la evaluacion (etiquetas think) |
| Repo | Hugging Face Thox-ai/Thox-Mira; paquete ejecutable en Ollama |

## Arquitectura y entrenamiento
La arquitectura corresponde al modelo base Qwen/Qwen3-4B, un transformer denso de 4B parametros. THOX no entrena pesos: la model card indica "configuration, not training" y "THOX did not train these weights". El repositorio contiene empaquetado (Modelfile y manifiesto), un perfil de persona (Mira, Knowledge SME) y un Knowledge Pack v0.1; la personalizacion se aplica como prompt de sistema y ajustes de ejecucion, no como ajuste de pesos.

La evaluacion publiada se ejecuto el 2026-12-03 sobre el modelo Ollama, con 150 items por conjunto, Ollama 0.40.17, thinking activado, semilla por item y un prompt de sistema simple (se reemplaza el prompt de persona propio de la pagina). La card advierte que no evaluo el modelo base y que los conjuntos pequenos tienen margen de ±4 puntos (150 items) a ±7 puntos (50 items), por lo que las diferencias pequenas deben tratarse como empates. No se describen datos de entrenamiento, composicion del dataset ni etapas de RLHF/DPO; toda la informacion de entrenamiento se delega al modelo base Qwen3-4B.

## Capacidades
- Generacion de texto en ingles con perfil de persona (Mira, especialista en conocimiento, recuperacion y runbooks).
- Razonamiento con thinking mode (etiquetas think), activado durante las mediciones.
- Resolucion de problemas matematicos: GSM8K y MATH niveles 1-4 evaluados.
- Llamada a herramientas: el 41,8% de 146 prompts de function calling produjo una llamada nativa; el 29,5% fue coincidencia exacta.
- Abstencion ante herramientas no aplicables: 100,0% de no-llamada en 100 preguntas sin herramienta adecuada.
- Respuestas largas: mediana de 1.045 tokens en GSM8K, 1.438 en MATH y 970 en ARC-C.
- Anclaje al Knowledge Pack: el modelo afirma basar los datos de THOX en las entradas suministradas y rechazar la confirmacion de estado de sistemas que no puede ver (capa de persona, no verificada en los numeros publicados).
- Capacidad multilingue limitada: solo ingles declarado.
- Sin vision, audio ni otras modalidades indicadas.

## Casos de uso
- Despliegue on-device en ThoxMini y ThoxClip: el fichero Q4_K_M de 2,50 GB ocupa 5.108 MB de RAM en pico con contexto de 16.384, lo que cabe en el Allwinner A733 con 12 GB y permite asistentes locales sin conexion.
- Asistente de conocimiento interno: el Knowledge Pack v0.1 y el perfil de persona permiten responder sobre procedimientos, runbooks y documentacion semantica citando las entradas suministradas.
- Automatizacion de soporte tecnico con herramientas: el 100% de no-llamada en preguntas sin herramienta limita las llamadas falsas, aplicable a triaje donde invocar una herramienta inexistente sea costoso.
- Agente local de operaciones: el modelo declina confirmar estado de sistemas que no observa, util como interfaz de consulta que obliga a usar herramientas reales en lugar de suposiciones.
- Resolucion de problemas matematicos y de logica en entornos sin red: GSM8K 88,0% y MATH 75,3% con Q4_K_M permiten evaluar cuentas, formulas y calculos sin enviar datos a la nube.
- Evaluacion comparativa de configuraciones personales: la misma medicion estandar de THOX se aplica a once personas, lo que sirve para estudiar como cambia el comportamiento con la misma base y ajustes distintos.
- Prototipado en Ollama: con `ollama run Thox-ai/thox-mira` se levanta un asistente de 4B orientado a conocimiento para demos de agentes locales con function calling basico (29,5% exacto, modesto).

## Benchmarks y rendimiento

| Test (150 items por conjunto, 2026-12-03) | THOX architecture base | Thox-Mira |
|---|---|---|
| GSM8K exactitud | no medido | 88,0% |
| MATH L1-4 exactitud | no medido | 75,3% |
| ARC-Challenge exactitud | no medido | 88,7% |
| Llamada nativa a herramienta | no medido | 41,8% |
| Coincidencia exacta de herramienta | no medido | 29,5% |
| No llamada cuando no aplica herramienta | no medido | 100,0% |
| Mediana de tokens en GSM8K | no medido | 1.045 |
| Mediana de tokens en MATH | no medido | 1.438 |
| Mediana de tokens en ARC-Challenge | no medido | 970 |

El empaquetado de la card publica tambien los resultados del fichero Q4_K_M: GSM8K 88,0%, MATH L1-4 75,3%, ARC-C 88,7% y tool calls 42% / 29,5%. La unica medicion adicional es throughput: 13,87 tok/s en generacion larga sobre CPU, medido el 2026-10-31, con huella de 3,89 GB. No hay datos de MMLU, HumanEval ni de comparacion con el base Qwen3-4B.

## Requisitos de hardware
- VRAM/RAM: Q4_K_M de 2,50 GB; pico de RAM medido en dispositivo: 5.108 MB con contexto de 16.384 tokens. Como referencia de inferencia en GPU, la huella de memoria del fichero es de unos 2,5 GB, con picos proporcionales a la longitud del contexto.
- GPU recomendadas: no indicadas por el autor. Por tamano, cualquier GPU con 8 GB o mas de VRAM puede cargar el Q4_K_M; en consumer, RTX 3060/4060 de 8 GB y superiores son suficientes. No hay datos de A100, H100 ni RTX 4090.
- Consumer GPU: si, cabe en tarjetas de 8 GB o mas con cuantizacion Q4_K_M.
- On-device: ThoxMini y ThoxClip (Allwinner A733, 12 GB de RAM), con Q4_K_M y contexto 16.384.
- Opciones de despliegue: Ollama (probado, version 0.40.17), llama.cpp (formato GGUF), integracion en llama.cpp-based.
- Latencia y throughput: 13,87 tok/s en generacion larga sobre CPU (medido 2026-10-31); no se publican latencias por peticion ni throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Thox-Mira | 4B (Qwen3-4B) | 16.384 en dispositivo | GSM8K 88,0%, MATH L1-4 75,3%, ARC-C 88,7%, tool call exacto 29,5% | Apache-2.0 | HF (empaquetado) y Ollama |
| Thox-ai/thoxagent-core-4b | 4B (mismos pesos, SHA256 compartido) | igual | igual (medicion compartida) | Apache-2.0 | Ollama |
| Qwen/Qwen3-4B (base) | 4B | no indicado en la informacion | no medido en la evaluacion THOX | Apache-2.0 | HF |
| Otras personas THOX (11 configuraciones) | 4B | 16.384 en dispositivo | no disponible | Apache-2.0 | Ollama/HF segun empaquetado |

La comparacion significativa es contra el propio base Qwen3-4B y contra thoxagent-core-4b, que sirve el mismo fichero de pesos con otro nombre, prompt y ajustes.

## Limitaciones y advertencias
- No es un modelo entrenado: la "persona" es una capa de configuracion; el comportamiento no esta garantizado por ajuste de pesos.
- El modelo base no fue evaluado en el mismo banco, por lo que no se puede atribuir la mejora o el deterioro a la configuracion.
- Conjuntos pequenos (150 items): margen de ±4 puntos, ampliado a ±7 en conjuntos de 50; las cifras cercanas deben tratarse como empates y las mediciones se hicieron en un solo PC.
- Exactitud de llamada a herramientas baja: 29,5% de coincidencia exacta y 41,8% de llamadas nativas; no es fiable para pipelines de agentes con argumentos estrictos.
- Repuestas muy largas (medianas de 970 a 1.438 tokens) impactan latencia y coste en produccion.
- Solo ingles; no hay soporte multilingue declarado.
- Riesgo de alucinacion en datos de THOX fuera del Knowledge Pack v0.1; la card afirma que el modelo declina confirmar estado de sistema, pero esa conducta no esta cuantificada en los resultados.
- La version anterior de la model card contenia afirmaciones no re-medidas ("Persona checks PASS", 13,87 tok/s y 3,89 GB) que no figuran en la medicion actual salvo el throughput.
- Licencia Apache-2.0: uso comercial permitido; no se añaden restricciones adicionales en la informacion disponible.
- Repositorio Hugging Face sin descargas ni likes registrados en la fecha de la ficha; el ejecutable real esta en Ollama.

## Enlaces
- Hugging Face: https://huggingface.co/Thox-ai/Thox-Mira
- Paquete Ollama (nombre del modelo): `Thox-ai/thox-mira` y `ollama run Thox-ai/thox-mira`
- Hub Ollama relacionado: https://ollama.com/Thox-ai/thox-mira
- Modelo con pesos compartidos: https://ollama.com/Thox-ai/thoxagent-core-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Recursos graficos de la card: https://huggingface.co/Thox-ai/Thox-Mira/resolve/main/assets/thox-mira-badges.png, https://huggingface.co/Thox-ai/Thox-Mira/resolve/main/assets/thox-mira-stack.png, https://huggingface.co/Thox-ai/Thox-Mira/resolve/main/assets/devices.svg, https://huggingface.co/Thox-ai/Thox-Mira/resolve/main/assets/thox-mira-accuracy.png, https://huggingface.co/Thox-ai/Thox-Mira/resolve/main/assets/thox-mira-tools.png, https://huggingface.co/Thox-ai/Thox-Mira/resolve/main/assets/thox-mira-tokens.png
