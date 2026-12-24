# Xylolabs/Sico-GUI-4B-Tenstorrent-Tensix

## Resumen

Sico-GUI-4B es un agente multimodal de interfaz grafica (GUI) para Android desarrollado por Microsoft Research dentro del proyecto Sico. Observa la pantalla del dispositivo mediante capturas y emite acciones estructuradas (tap, type, scroll, navigate, answer) codificadas como llamadas a herramienta en JSON con etiquetas XML, completando tareas de extremo a extremo sin intervencion humana. Deriva de Qwen/Qwen3.5-4B tras siete rondas de "co-evolucion dato-modelo", una metodologia en la que las interacciones del propio agente alimentan el siguiente ciclo de entrenamiento.

La ficha que nos ocupa, Xylolabs/Sico-GUI-4B-Tenstorrent-Tensix, es una cuantizacion especifica de ese modelo base para el acelerador Tenstorrent Blackhole (arquitectura Tensix), con pesos en formato block-floating-point (BFP4 y BFP8) tanto para el codificador de vision como para el modelo de lenguaje. La relevancia radica en que no es una cuantizacion generica de GGUF o AWQ, sino una adaptacion de bajo nivel al silicio de Tenstorrent, con metricas de fidelidad (PCC por capa, error relativo L2) y de rendimiento previas sobre 1, 2 y 4 chips.

El modelo base tiene 4.000 millones de parametros, contexto de 262.144 tokens, licencia MIT y una ventana de entrenamiento de octubre a noviembre de 2026 sobre 8 GPU NVIDIA H20 durante 3,4 dias. El repositorio pesa 18,2 GB y contiene las dos variantes de cuantizacion junto con el material de referencia del proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje multimodal decoder-only (imagen + texto a texto), basado en Qwen3.5-4B; cuantizado con el pipeline tensix-bfp-gptq de Xylolabs |
| Parametros totales | 4B (tamano declarado del modelo base Sico-GUI-4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (modelo base); max_seq de 4.224 tokens evaluado en la configuracion Tenstorrent documentada |
| Tipos de cuantizacion | BFP4 y BFP8 (block floating point para Tenstorrent Tensix); embeddings, normas, convoluciones y cabeza de salida permanecen en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (carpetas bfp4/ y bfp8/) |
| Subdirectorios | bfp4/ y bfp8/, cada uno con pesos del language_model (248 matrices) y del vision_encoder (98 matrices) |

## Arquitectura y entrenamiento

El modelo base Sico-GUI-4B es un transformer decoder-only multimodal que recibe como entrada una tarea de usuario en texto, una captura de pantalla actual y resumenes de los pasos anteriores; genera un bloque de razonamiento, un resumen de paso y un bloque de llamada a herramienta con una accion JSON etiquetada en XML. Esta construido sobre Qwen/Qwen3.5-4B y fue entrenado durante octubre y noviembre de 2026 en 8 GPU NVIDIA H20 (3,4 dias en total) a lo largo de siete rondas de co-evolucion dato-modelo, un bucle cerrado en el que las experiencias de interaccion del agente se convierten en datos de entrenamiento para la iteracion siguiente.

La variante Xylolabs aplica cuantizacion block-floating-point mediante GPTQ sobre los pesos del modelo y del codificador de vision. Se cuantizaron 248 matrices en el modelo de lenguaje y 98 en el codificador de vision. La fidelidad se reporta con la correlacion de Pearson (PCC) minima por capa y el error relativo L2 medio:

| Variante | Submodulo | Matrices | PCC minima | Rel-L2 medio |
|---|---|---:|---:|---:|
| BFP4 (bfp4/) | language_model | 248 | 0.991458 | 0.11357 |
| BFP4 (bfp4/) | vision_encoder | 98 | 0.989297 | 0.11648 |
| BFP8 (bfp8/) | language_model | 248 | 0.999963 | 0.00759 |
| BFP8 (bfp8/) | vision_encoder | 98 | 0.999953 | 0.00772 |

## Capacidades

- Generacion de acciones GUI estructuradas: tap, type, scroll, navigate y answer, emitidas como llamada a herramienta JSON con etiquetas XML.
- Razonamiento explicito por paso: bloque de razonamiento y resumen antes de la accion ejecutada.
- Comprension de capturas de pantalla de Android como entrada visual junto con la instruccion de texto.
- Razonamiento multipaso y ejecucion de tareas de extremo a extremo en entornos moviles, con resumenes de pasos previos como memoria de trabajo.
- Soporte de tool calling / function calling mediante bloques de accion estructurados.
- Ventana de contexto de 262.144 tokens en el modelo base, adecuada para historial largo de acciones y resumenes acumulados.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales: variantes cuantizadas BFP4 y BFP8 listas para ejecucion en Tenstorrent Blackhole con el runner tensix-runner y los kernels tensix-kernels.

## Casos de uso

- Automatizacion de tareas de Android de extremo a extremo: el agente recibe "activate Wi-Fi and turn off Bluetooth" y emite una secuencia de taps y scrolls sobre las pantallas del dispositivo; adecuado porque el modelo esta entrenado especificamente sobre trayectorias de Android con retroalimentacion de capturas.
- Agentes de automatizacion de pruebas QA moviles: integrado en un pipeline de CI que lanza un emulador Android, captura pantalla y llama al modelo para navegar por la interfaz y completar flujos de regresion; la salida JSON permite evaluar el exito por accion.
- Asistente de accesibilidad para usuarios con dificultad motora: el modelo interpreta la pantalla actual y propone la accion siguiente basandose en la instruccion descrita por el usuario.
- Gestion de aplicaciones en flotas de dispositivos: en un despliegue con 1 chip Blackhole, el modelo ofrece tag throughput de 89,78 tok/s (bfp4) con 64,9 W, lo que permite ejecutar agentes de configuracion en Edge sin dependencia de cloud.
- Automatizacion de compras o navegacion en aplicaciones: el modelo emite scroll y tap sobre listados y formularios, encadenando pasos con el historial de capturas hasta completar el flujo.
- Investigacion sobre co-evolucion dato-modelo: el paquete permite reproducir y comparar el comportamiento del modelo cuantizado frente al modelo base y evaluar el impacto de BFP4/BFP8 en tareas GUI.
- Validacion de cuantizacion en hardware Tenstorrent: la ficha reporta paridad greedy frente a referencia CPU (32/32 en bfp4 con 1 chip; 31+1/32 con 4 chips), util para caracterizar el impacto de la cuantizacion en agentes ricos en reasoning.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole p300c (180 W TDP nominal, relojes de serie, batch 1, decodificacion traceada de texto, MTP desactivado, max_seq = 4.224). Datos tomados del README del modelo:

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | tg512 sostenido (tok/s) | TDP medido (W) | Energia (J/tok) | Paridad vs referencia CPU |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| bfp4/ | 1 | 3.790,49 | 89,78 | 86,37 | 98,97 | 64,9 | 0,655 | 32/32 greedy |
| bfp4/ | 2 | 5.397,77 | 118,65 | 115,71 | 131,47 | 118,0 | 0,897 | 32/32 greedy |
| bfp4/ | 4 | 5.192,60 | 159,25 | 155,78 | 173,83 | 205,9 | 1,184 | 31+1/32 greedy |
| bfp8/ | 1 | 2.969,15 | 49,71 | 48,81 | 51,47 | 60,2 | 1,169 | 32/32 greedy |
| bfp8/ | 2 | 4.869,56 | 76,34 | 72,25 | 80,69 | 119,1 | 1,477 | 32/32 greedy |
| bfp8/ | 4 | 4.996,87 | 111,17 | 109,62 | 123,43 | 220,0 | 1,782 | 32/32 greedy |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, ScreenSpot, AndroidControl, etc.) en la informacion disponible.

## Requisitos de hardware

- Dispositivo objetivo: Tenstorrent Blackhole, p300c (180 W TDP). Configuraciones validadas con 1, 2 y 4 chips; 2 y 4 chips usan topologia TP2/TP4 sobre FABRIC_1D_RING.
- VRAM / memoria: no disponible. El despliegue documentado es en silicio Tenstorrent, no en GPU NVIDIA/AMD. El repositorio pesa 18,2 GB y contiene los dos formatos.
- GPU recomendadas para el modelo base (orientativo, no reportado en esta ficha): no disponible.
- Caben en GPU consumer: no se documenta; el soporte es para Tenstorrent Tensix y la decodificacion textual esta optimizada para ese backend.
- Despliegue: tensix-runner con tensix-kernels (`tensix-runner run bfp4 --kernels --image screen.png --prompt "Click the settings button."`). No hay mencion de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks. El modelo entra con 4.224 tokens de secuencia maxima en las pruebas, muy por debajo de la ventana de 262.144 del base.
- Consumo: 60,2 a 220,0 W segun variante y numero de chips; eficiencia de 0,655 J/tok (bfp4, 1 chip) a 1,782 J/tok (bfp8, 4 chips).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Rendimiento documentado |
|---|---|---:|---|---|---|
| Xylolabs/Sico-GUI-4B-Tenstorrent-Tensix (BFP4) | 4B | 262.144 (base); 4.224 en pruebas | Tenstorrent Blackhole (1-4 chips) | MIT | 89,78 tok/s a 64,9 W (1 chip); pp512 3.790,49 tok/s |
| Xylolabs/Sico-GUI-4B-Tenstorrent-Tensix (BFP8) | 4B | 262.144 (base); 4.224 en pruebas | Tenstorrent Blackhole (1-4 chips) | MIT | 49,71 tok/s a 60,2 W (1 chip); pp512 2.969,15 tok/s |
| microsoft/Sico-GUI-4B | 4B | 262.144 | GPU estandar | MIT | no disponible en esta ficha |
| microsoft/Sico-GUI-2B / 9B | 2B / 9B | 262.144 | GPU estandar | MIT | no disponible en esta ficha |

## Limitaciones y advertencias

- Sesgos conocidos: no hay informacion publicada sobre sesgos de genero, etnia, idioma o accesibilidad del modelo base ni de la cuantizacion.
- Riesgo de alucinacion: el modelo emite acciones JSON sobre capturas reales; en tareas abiertas puede producir coordenadas o acciones plausibles pero incorrectas. La paridad greedy de 31+1/32 en bfp4 con 4 chips indica que la cuantizacion introduce diferencias de decodificacion en una de 32 generaciones de referencia.
- Solo Android: el modelo esta entrenado para entornos Android. No se documenta soporte para iOS, escritorio ni web.
- Contexto practico reducido frente al teorico: la ventana del base es 262.144 tokens, pero la configuracion Tenstorrent reportada usa max_seq = 4.224. Consecuencias: historial de pasos limitado y riesgo de truncado en tareas GUI muy largas.
- Idioma: la informacion de idiomas soportados no esta disponible; la model card no detalla cobertura multilingue.
- Licencia MIT: permite uso comercial y modificaciones. La cuantizacion hereda la licencia del base. Aun asi, conviene revisar las condiciones del proyecto Sico y del repositorio tensix-bfp-gptq.
- Hardware especifico: no es un modelo ejecutable en GPU heterogenea ni en CPU con los runners habituales. Requiere hardware Tenstorrent Blackhole y los repositorios tensix-runner y tensix-kernels.
- Configuracion de evaluacion: todos los benchmarks reportados son de decodificacion textual (path text) con MTP off y batch 1; no hay metricas de la ruta multimodal (captura de pantalla) ni de calidad de accion en Benchmarks GUI publicos.
- Estado del modelo: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay garantia de soporte activo.
- No afiliado a Tenstorrent: el proyecto es comunitario, sin respaldo ni patrocinio de Tenstorrent Inc.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-4B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-4B
- Familia Sico-GUI en HF: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Sico-GUI-0.8B: https://huggingface.co/microsoft/Sico-GUI-0.8B
- Sico-GUI-2B: https://huggingface.co/microsoft/Sico-GUI-2B
- Sico-GUI-9B: https://huggingface.co/microsoft/Sico-GUI-9B
- Repositorio Sico: https://github.com/microsoft/Sico
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Harness de Sico-GUI: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Publicacion Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/sico-gui-4b-tenstorrent-tensix/
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
