# Xylolabs/Sico-GUI-4B-Tenstorrent-Tensix

## Resumen

Sico-GUI-4B-Tenstorrent-Tensix es una distribucion de pesos precalibrados del modelo multimodal microsoft/Sico-GUI-4B, preparada por Xylolabs para su ejecucion sobre aceleradores Tenstorrent (arquitectura Tensix). No se trata de un modelo nuevo, sino de una version cuantizada en formatos de coma flotante en bloque (BFP) propietarios del hardware Tenstorrent: `bfloat8_b` (mantisa de 7 bits) y `bfloat4_b` (mantisa de 3 bits), almacenados en safetensors BF16 ya ajustados a la rejilla exacta de exponente compartido de 16 elementos.

El modelo subyacente, Sico-GUI-4B, es un agente multimodal de interfaz grafica para Android desarrollado por Microsoft Sico. Observa la pantalla del telefono mediante capturas y emite acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo. Deriva de Qwen3.5-4B y combina un codificador de vision con un modelo de lenguaje hibrido Gated DeltaNet / Attention. Su ventana de contexto alcanza los 262.144 tokens.

La relevancia de esta distribucion radica en que permite desplegar un agente GUI de 4B en hardware Tenstorrent sin deriva de re-redondeo al cargar con `ttnn.bfloat8_b` o `ttnn.bfloat4_b`, y con mejor precision que el redondeo al vecino mas cercano (RTN) en las 346 matrices lineales 2D cuantizadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only multimodal (imagen + texto → texto); codificador de vision Qwen3.5 + LM hibrido Gated DeltaNet / Attention |
| Parametros totales | 4B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | BFP `bfloat8_b` (7 bits de mantisa) y `bfloat4_b` (3 bits de mantisa), rejilla de exponente compartido de 16 elementos |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (BF16 pre-ajustado a rejillas BFP de Tensix) |
| Matrices cuantizadas | 346 matrices lineales 2D (248 en LM, 98 en vision encoder) |
| Conservado en BF16 | Embeddings, norms, biases, convoluciones de patch, `conv1d` depthwise y cabeza de salida |
| Hardware objetivo | Tenstorrent Tensix (`ttnn.bfloat8_b` / `ttnn.bfloat4_b`) |
| Modelo base | microsoft/Sico-GUI-4B (revision 4761338ce00b) |
| Fecha de publicacion | 5 de diciembre de 2026 |

## Arquitectura y entrenamiento

El modelo base Sico-GUI-4B es un LM decoder-only multimodal que combina un codificador de vision (Qwen3.5 Vision Encoder) con un modelo de lenguaje hibrido que alterna capas Gated DeltaNet y atencion clasica. Se entrena en siete rondas de co-evolucion datos-modelo: cada ronda, un modelo mas fuerte explora mas trayectorias, enriquece el grafo de maquina de estados (SMG) de cada aplicacion y genera nuevas tareas y datos de entrenamiento para la siguiente ronda. El entrenamiento se realizo entre octubre y noviembre de 2026 sobre 8 GPU NVIDIA H20 durante 3,4 dias en total.

Esta distribucion concreta no reentrena el modelo: aplica una calibracion post-entrenamiento para llevar cada proyeccion lineal 2D a la rejilla BFP exacta de Tensix. El metodo combina una busqueda de exponente compartido (`shift in (-2, -1, 0, 1)`) por bloque de 16 elementos, que equilibra el recorte de valores atipicos frente a la resolucion fina de mantisa, y un descenso por coordenadas espectral-Gram de 4 barridos que preserva el subespacio singular derecho dominante de cada proyeccion, con una guarda de aceptacion monotona por fila frente a RTN. El resultado es que las 346 matrices mejoran o igualan a RTN.

## Capacidades

- Generacion de texto y razonamiento multimodal sobre capturas de pantalla de Android.
- Emision de acciones GUI estructuradas en JSON con etiquetas XML: tap, type, scroll, navigate y answer.
- Tool calling / function calling mediante bloques de llamada a herramienta con accion JSON.
- Razonamiento multi-paso: produce un bloque de razonamiento y un resumen de paso antes de cada accion.
- Comprension de imagenes (image-text-to-text) mediante el codificador de vision Qwen3.5.
- Gestion de contexto largo gracias a sus 262.144 tokens, util para resumenes de pasos previos.
- Capacidades multilingues: no disponible.
- Modo thinking explicito: no disponible como etiqueta separada; el razonamiento se emite en un bloque estructurado.

## Casos de uso

- Automatizacion de tareas en Android: el agente recibe una tarea en lenguaje natural y la ejecuta emitiendo taps, escritura y scrolls sobre la app correspondiente, con razonamiento por paso.
- Testing automatizado de aplicaciones moviles: se puede usar para recorrer flujos de UI de extremo a extremo y validar que las pantallas y transiciones funcionan como se espera.
- Asistencia de accesibilidad: un usuario con dificultades motoras describe una tarea y el agente opera el telefono en su nombre mediante acciones estructuradas.
- RPA movil en dispositivos de campo: despliegue en hardware Tenstorrent de bajo consumo para automatizar tareas repetitivas en flotas de terminales Android.
- Extraccion de informacion de pantallas: el bloque de respuesta `answer` permite leer y resumir contenido visible en la UI sin necesidad de ejecutar acciones.
- Investigacion en agentes GUI: la ventana de 262.144 tokens y el formato de trayectoria estructurada facilitan la recoleccion de datos para co-evolucion datos-modelo.
- Despliegue en edge con Tenstorrent: la version `bfp4` reduce el peso de las 346 matrices lineales manteniendo PCC de salida de 0,9934, adecuada para entornos con memoria limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta metricas de fidelidad de la calibracion frente a RTN:

| Variante | Subsistema | Matrices | Min output PCC (RTN → calibrado) | Rel-L2 medio (RTN → calibrado) | Caida de loss ponderada |
|---|---|---:|---:|---:|---:|
| bfp8 | language_model | 248 | 0,999963 → 0,999963 | 0,00762 → 0,00759 | +1,3% |
| bfp8 | vision_encoder | 98 | 0,999953 → 0,999953 | 0,00775 → 0,00772 | +1,9% |
| bfp4 | language_model | 248 | 0,991448 → 0,991458 | 0,11688 → 0,11357 | +6,8% |
| bfp4 | vision_encoder | 98 | 0,989132 → 0,989297 | 0,11895 → 0,11648 | +14,5% |

Agregados: `bfp8` pasa de PCC medio 0,999971 a 0,999971 y Rel-L2 de 0,00766 a 0,00763; `bfp4` pasa de PCC 0,993106 a 0,993431 y Rel-L2 de 0,11747 a 0,11440. En ambos casos, 346/346 matrices mejoran o igualan a RTN.

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent con arquitectura Tensix; no esta pensado para GPU convencional sin conversion previa.
- VRAM estimada: no disponible para GPU; en Tensix el consumo depende de la variante (`bfp8` o `bfp4`) y del reparto de memoria del dispositivo.
- GPU recomendadas: no aplica a esta distribucion; el modelo base se entreno en 8 × NVIDIA H20.
- Cabe en consumer GPU: no directamente en esta version; para GPU habria que usar los pesos originales de microsoft/Sico-GUI-4B.
- Opciones de despliegue: `ttnn` con `ttnn.bfloat8_b` o `ttnn.bfloat4_b`; no se documentan vLLM, llama.cpp, Ollama ni TGI para esta distribucion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware / formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/Sico-GUI-4B-Tenstorrent-Tensix | 4B | 262.144 | MIT | Tensix BFP (bfp8/bfp4) | Esta distribucion, precalibrada para Tenstorrent |
| microsoft/Sico-GUI-4B | 4B | 262.144 | MIT | BF16 safetensors | Modelo base original, para GPU/CPU |
| microsoft/Sico-GUI-2B | 2B | no disponible | MIT | no disponible | Version menor de la misma familia |
| microsoft/Sico-GUI-9B | 9B | no disponible | MIT | no disponible | Version mayor de la misma familia |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento funcional entre estas variantes.

## Limitaciones y advertencias

- Esta distribucion esta atada a hardware Tenstorrent; cargarla en GPU o CPU requiere reconvertir los pesos y pierde la ventaja de calibracion.
- La cuantizacion `bfp4` introduce un Rel-L2 medio de 0,1144, notablemente superior al de `bfp8` (0,00763); puede degradar tareas que dependan de precision fina en la UI.
- El modelo base es un agente GUI para Android; su ambito esta limitado a ese dominio y no es un LM de proposito general.
- Riesgo de alucinacion en la interpretacion de pantallas y en la generacion de acciones JSON mal formadas.
- Idiomas soportados no documentados; no se garantiza cobertura multilingue.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia MIT permite uso comercial, pero conviene verificar los terminos del modelo base y de los datos de entrenamiento originales.
- La model card no reporta evaluaciones de tareas reales, solo metricas de fidelidad de calibracion; el rendimiento funcional en produccion no esta validado en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-4B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-4B
- Coleccion Sico-GUI: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repositorio GitHub Sico: https://github.com/microsoft/Sico
- Harness de codigo: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Publicacion Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Sico-GUI-0.8B: https://huggingface.co/microsoft/Sico-GUI-0.8B
- Sico-GUI-2B: https://huggingface.co/microsoft/Sico-GUI-2B
- Sico-GUI-9B: https://huggingface.co/microsoft/Sico-GUI-9B
