# Thox-ai/ThoxIOS-Micro-0.5B

## Resumen
ThoxIOS-Micro-0.5B es un modelo derivado de Qwen2.5-0.5B-Instruct publicado por Thox-ai y empaquetado para Ollama con una configuracion denominada THOX iOS. Conviene leerlo con precision: el autor indica que no ha entrenado los pesos, sino que ha publicado el "packaging" (Modelfile, manifest y un knowledge pack propio) sobre la base de Qwen, presentando la variante como una configuracion derivada orientada a clasificacion de intenciones y pequenas decisiones tipo ThoxMind.

El modelo se distribuye como build GGUF Q4_K_M de 398 MB, orientado a ejecucion local y mobile/on-device con llama.cpp y Ollama, con licencia Apache-2.0 heredada de Qwen2.5-0.5B-Instruct. Su relevancia practica es limitada frente a la base original: el valor esta en el empaquetado y en el system profile de THOX, no en un salto de calidad medido (el autor no evaluo la base en la misma tabla de resultados). El repo de Hugging Face ocupa 0.0 GB porque solo contiene archivos de empaquetado y documentacion, no los pesos.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, Qwen2.5-0.5B-Instruct (base); no se publica detalle adicional en la model card |
| Parametros totales | 0,5B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (398 MB); no se listan otras cuantizaciones |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 (heredada de Qwen2.5-0.5B-Instruct; elementos THOX: system profile, knowledge pack y packaging) |
| Formato de pesos | Ollama Modelfile / GGUF (Q4_K_M); llama.cpp; pesos base de Qwen |

## Arquitectura y entrenamiento
La arquitectura subyacente es la de Qwen/Qwen2.5-0.5B-Instruct, un transformer denso de 0,5B parametros, mas un modelo base de instrucciones alineado por el publicador original. Thox-ai declara explicitamente que no ha entrenado los pesos: el repositorio es un empaquetado con Modelfile (1257 B), manifest.json (424 B) y thox-knowledge-v0.1.jsonl (4652 B, 8 entradas publicas verificadas). El system profile de THOX iOS y la version del knowledge pack se aplican como capa de configuracion, no como fine-tuning.

El repo de peso de Hugging Face es de 0.0 GB porque no contiene pesos; el modelo ejecutable se sirve en Ollama como `Thox-ai/thox-ios-micro-0.5b` (0.40 GB, misma build Q4_K_M del modelo base). No se publica informacion sobre dataset de entrenamiento, RLHF/DPO ni innovaciones tecnicas adicionales.

## Capacidades
- Generacion de texto en ingles para tareas cortas.
- Clasificacion de intenciones y decisiones pequenas tipo ThoxMind, segun el proposito declarado del pack.
- Function calling nativo en formato Ollama: 93,2% de llamadas natives sobre 146 prompts held-out, pero solo 24,0% de coincidencias exactas.
- Abstenerse de llamar a herramientas cuando ninguna aplica: 68,0% en 100 prompts de control.
- Raciocinio aritmetico basico: GSM8K 36,7% y MATH L1-4 45,3%.
- Conocimiento general: ARC-Challenge 44,0%.
- Ejecucion local en Ollama con Modelfile y knowledge pack v0.1 (8 entradas).
- No se declaran capacidades de vision, audio, agentes multi-paso largos ni multilingues aparte del ingles.

## Casos de uso
- Clasificacion de intenciones en apps iOS: el modelo responde en muy pocos tokens (mediana de 10 en ARC, 262 en GSM8K) y cabe en 398 MB, lo que lo hace adecuado para enrutar ordenes cortas en movil antes de llamar a un modelo mayor.
- Enrutamiento de tool calls en pipelines locales: con 93,2% de llamadas natives, puede decidir que funcion invocar (por ejemplo, abrir una accion del sistema); dado el 24% de coincidencias exactas, conviene validar la salida antes de ejecutar.
- Asistente de decisiones pequenas en el dispositivo: tareas de una sola vuelta (etiquetado, elegir entre opciones fijas) donde la latencia y el tamano importan mas que la precision fina.
- Demos de ejecucion local con Ollama: `ollama run Thox-ai/thox-ios-micro-0.5b` permite probar un flujo completo sin GPU, util para validar integraciones antes de escalar a un modelo mayor.
- Control de abstenerse cuando no hay herramienta: el 68% de no-call en prompts sin herramienta valida es suficiente para prototipos de guardarrails en agentes pequenos, no para produccion sin validacion.
- Evaluacion comparativa de configuraciones THOX: el manifest y el knowledge pack permiten versionar el system profile; util para reproducir resultados del 13-12-2026 con el mismo seed y conjunto de 150 items.

## Benchmarks y rendimiento
Evaluacion estandar THOX del 13-12-2026, 150 items por conjunto, Ollama 0.40.22, sin thinking mode, seed por item, system prompt plano. La base no fue evaluada en la misma tabla.

| Test | Base | ThoxIOS-Micro-0.5B |
|---|---|---|
| GSM8K accuracy | no medido | 36,7% |
| MATH L1-4 accuracy | no medido | 45,3% |
| ARC-Challenge accuracy | no medido | 44,0% |
| Tool calls: native call made | no medido | 93,2% |
| Tool calls: exact match | no medido | 24,0% |
| No call cuando no hay herramienta | no medido | 68,0% |
| GSM8K median reply tokens | no medido | 262 |
| MATH median reply tokens | no medido | 363 |
| ARC median reply tokens | no medido | 10 |

El propio autor indica ±4 puntos de margen a 150 items y ±7 a 50, y que las cifras proximas deben leerse como empate. Ademas reporta 61,97 tok/s long-form medidos el 31-10-2026; no se detallan las condiciones en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: la build Q4_K_M pesa 398 MB; el peso completo cabe en menos de 1 GB de memoria en GPU o RAM. El autor publica 0,40 GB para la version de Ollama.
- GPU recomendadas: no se especifican en la model card. El modelo esta pensado para dispositivos THOX (PC / GPU) y para ejecucion CPU en Ollama.
- Cabida en GPU de consumo: si, cabe con holgura en cualquier GPU consumer por tamano; el autor no certifica el ajuste en dispositivo ("device fit not measured yet").
- Despliegue: Ollama (probado con 0.40.22) y llama.cpp por el formato GGUF; no se declara soporte de vLLM ni TGI.
- Latencia y throughput: 61,97 tok/s long-form segun la model card anterior, en condiciones no detalladas. No hay cifras de latencia por peticion.

## Comparativa con modelos similares
| Criterio | ThoxIOS-Micro-0.5B | Qwen2.5-0.5B-Instruct | Otros micro (0,5B-1B) |
|---|---|---|---|
| Parametros | 0,5B | 0,5B | no disponible |
| Contexto | no disponible | no disponible en la informacion | no disponible |
| Rendimiento | GSM8K 36,7%, MATH L1-4 45,3%, ARC 44,0% | no medido en la misma tabla | no disponible |
| Licencia | Apache-2.0 (heredada) | Apache-2.0 | no disponible |
| Disponibilidad | HF (solo empaquetado) y Ollama | Hugging Face y llama.cpp | no disponible |
| Particularidad | system profile y knowledge pack THOX; pesos sin reentrenar | base oficial | no disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada; la unica comparacion posible es contra la base Qwen, que no fue evaluada junto al pack.

## Limitaciones y advertencias
- "Configuration, not training": los pesos son los de Qwen2.5-0.5B-Instruct; el autor no los entreno. Cualquier mejora atribuida al pack debe leerse como configuracion, no como fine-tuning.
- Tool calling con exactitud baja: 24,0% de coincidencias exactas frente a 93,2% de llamadas natives; no usar en agentes que ejecuten acciones sin validacion posterior.
- Idiomas: solo ingles.
- Evaluacion estadisticamente limitada: 150 items por prueba, ±4 puntos de margen, una sola ejecucion, un solo PC.
- La base no se evaluo en la misma tabla, por lo que no hay evidencia publicada de ganancia sobre el modelo original.
- Ajuste en dispositivo no medido ("not qualified on device hardware"); no asumir rendimiento en iPhone o dispositivos THOX sin pruebas previas.
- Riesgo de alucinacion y sesgos no medidos en la model card; al ser un 0,5B, esperable en tareas abiertas.
- El repositorio de HF no contiene pesos (0.0 GB), solo packaging y documentacion; los resultados dependen de la version servida en Ollama.
- Licencia Apache-2.0 heredada; revisar condiciones si se redistribuye el packaging THOX.
- El knowledge pack tiene solo 8 entradas; no es una base de conocimiento robusta.

## Enlaces
- Hugging Face: https://huggingface.co/Thox-ai/ThoxIOS-Micro-0.5B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Ollama: `ollama run Thox-ai/thox-ios-micro-0.5b`
- Imagenes del repo: https://huggingface.co/Thox-ai/ThoxIOS-Micro-0.5B/resolve/main/assets/thox-ios-micro-0.5b-badges.png ; https://huggingface.co/Thox-ai/ThoxIOS-Micro-0.5B/resolve/main/assets/thox-ios-micro-0.5b-stack.png ; https://huggingface.co/Thox-ai/ThoxIOS-Micro-0.5B/resolve/main/assets/thox-ios-micro-0.5b-accuracy.png ; https://huggingface.co/Thox-ai/ThoxIOS-Micro-0.5B/resolve/main/assets/thox-ios-micro-0.5b-tools.png ; https://huggingface.co/Thox-ai/ThoxIOS-Micro-0.5B/resolve/main/assets/thox-ios-micro-0.5b-tokens.png
- No se han encontrado papers, blogs ni demos adicionales en la busqueda web proporcionada.
