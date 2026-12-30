# Xylolabs/Sico-GUI-9B-MLX-6bit

## Resumen

Sico-GUI-9B-MLX-6bit es la version cuantizada a 6 bits en formato MLX del modelo multimodal Sico-GUI-9B de Microsoft Research, desarrollado dentro del proyecto Sico. El modelo original es un agente de interfaz grafica orientado a Android: observa la pantalla mediante capturas de imagen y emite acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo. Esta version ha sido convertida y cuantizada por Xylolabs para su ejecucion en Apple Silicon mediante `mlx-lm` y `mlx-vlm`.

El modelo base deriva de Qwen3.5-9B y ha sido ajustado a lo largo de siete rondas de coevolucion datos-modelo, un bucle cerrado en el que las interacciones del modelo alimentan la siguiente ronda de datos de entrenamiento. La cuantizacion a 6 bits reduce el peso del repositorio a unos 8,19 GB, con una divergencia KL media de 0,0043 frente al original en BF16 y una coincidencia top-1 del 97,10 %, lo que lo convierte en un equilibrio razonable entre tamano y fidelidad para equipos con memoria unificada.

Su relevancia actual reside en que permite ejecutar localmente un agente GUI de 9B con ventana de contexto de 262.144 tokens sobre hardware de Apple, sin depender de infraestructura en la nube, y con licencia MIT tanto para el modelo base como para esta conversion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal decoder-only (imagen + texto -> texto) |
| Parametros totales | 9B (segun model card del base; recuento no verificado en el repo cuantizado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 6 bits (OBS) en MLX; el codificador visual permanece en BF16 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), 2 shards |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal decoder-only que procesa una tarea de usuario en texto, la captura de pantalla actual y resumenes de los pasos previos, y produce un bloque de razonamiento seguido de un bloque de llamada a herramienta con una accion JSON etiquetada en XML. El modelo original se entreno entre octubre y noviembre de 2026 sobre 8 GPU NVIDIA H20 durante 4,5 dias repartidos en siete rondas de coevolucion datos-modelo, con una fecha de publicacion el 4 de diciembre de 2026.

La innovacion principal es el esquema de coevolucion: en cada ronda, un modelo mas fuerte explora trayectorias adicionales que enriquecen el grafo de maquina de estados (SMG) de cada aplicacion, generando datos que refinan el modelo en la ronda siguiente. Esta version de Xylolabs aplica cuantizacion de 6 bits mediante OBS (Optimal Brain Surgeon) sobre los pesos del modelo, manteniendo el codificador visual en BF16. El repositorio tiene 8,2 GB y se publico el 5 de diciembre de 2026, con una actualizacion el 22 de diciembre para corregir los nombres de tensores de vision en `model-00002-of-00002.safetensors`.

## Capacidades

- Generacion de acciones GUI estructuradas en Android: tap, type, scroll, navigate y answer.
- Razonamiento multimodal: interpreta capturas de pantalla junto con la tarea del usuario y el historial de pasos.
- Bloque de razonamiento explicito seguido de una llamada a herramienta con accion JSON etiquetada en XML.
- Soporte de tool calling y ejecucion de agentes multi-paso con resumenes de pasos previos.
- Ventana de contexto de 262.144 tokens, adecuada para tareas largas con muchos pasos encadenados.
- Capacidades conversacionales multi-turno con estado persistente entre pasos.
- Capacidades especiales: modo agente GUI, razonamiento por pasos y accion estructurada.
- Soporte multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Automatizacion de pruebas en Android: el modelo puede recibir capturas de pantalla sucesivas de un emulador y emitir acciones tap y type para reproducir flujos de usuario de extremo a extremo, con la ventaja de no requerir scripts de localizacion de elementos escritos a mano.
- Agentes GUI para accesibilidad: integrado en una aplicacion que asiste a usuarios con movilidad reducida, el modelo traduce instrucciones en lenguaje natural en acciones sobre la pantalla y valida el estado tras cada paso mediante la captura siguiente.
- Asistente de navegacion dentro de aplicaciones: con su contexto de 262.144 tokens, puede mantener el historial completo de una sesion larga y responder preguntas sobre el estado actual de la interfaz y los pasos ya realizados.
- Generacion de datos sinteticos de interaccion: al ejecutarse con `mlx-vlm` sobre Apple Silicon, permite producir trayectorias etiquetadas de forma local y barata, utiles para alimentar bucles de coevolucion como el del proyecto Sico.
- Investigacion sobre agentes GUI en local: para grupos que no disponen de GPU en la nube, la cuantizacion a 6 bits permite iterar sobre prompts y politicas de agente en un Mac con memoria unificada.
- Orquestacion de tareas administrativas en movilidad: el modelo puede encadenar apertura de aplicaciones, relleno de formularios y navegacion entre pantallas, devolviendo el resumen de cada paso en el bloque de razonamiento para auditoria posterior.

## Benchmarks y rendimiento

La model card de esta cuantizacion publica metricas de divergencia KL frente al original en BF16 y coincidencia top-1 media, ademas de un test cualitativo de lectura de un interruptor de Wi-Fi en una captura de Android:

| Version | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 5,89 GB | 0,0848 | 0,0991 | 0,0812 | 87,45 % |
| Xylolabs MLX 4-bit | 6,57 GB | 0,0282 | 0,0361 | 0,0276 | 92,51 % |
| **Xylolabs MLX 6-bit** | 8,19 GB | 0,0043 | 0,0041 | 0,0035 | 97,10 % |
| Xylolabs MLX 8-bit | 10,43 GB | 0,0003 | 0,0003 | 0,0002 | 99,19 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, evaluaciones GUI como AndroidControl o ScreenSpot) en la informacion disponible.

## Requisitos de hardware

- Inferencia recomendada en hardware Apple Silicon con memoria unificada; el modelo esta publicado exclusivamente en formato MLX.
- Memoria aproximada: unos 8,19 GB de pesos en 6 bits, mas la sobrecarga del contexto. Para una ventana de 262.144 tokens es necesario un Mac con memoria unificada alta (los modelos de 64 GB o mas son el objetivo realistamente soportado por MLX).
- El codificador visual permanece en BF16, por lo que el pico de memoria al procesar capturas de pantalla es mayor que el de solo los pesos cuantizados.
- En Mac consumer, los equipos con 32 GB de memoria unificada pueden ejecutar el modelo con contextos moderados; con 24 GB solo es viable con secuencias cortas.
- Despliegue: `mlx-lm` para generacion de texto e `mlx-vlm` para entrada imagen-texto. La model card incluye ademas un cuaderno especifico de `Neywa-Labs/mlx-vlm` orientado a agentes.
- No esta pensado para vLLM, llama.cpp, Ollama ni TGI, que no cargan pesos MLX.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

Dentro de la propia familia de cuantizaciones de Xylolabs, la 6-bit ocupa un punto intermedio de tamano con un salto de calidad claro respecto a la 4-bit:

| Modelo | Tamano | Media top-1 | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| Xylolabs MLX 3-bit | 5,89 GB | 87,45 % | MIT | Hugging Face |
| Xylolabs MLX 4-bit | 6,57 GB | 92,51 % | MIT | Hugging Face |
| **Xylolabs MLX 6-bit** | 8,19 GB | 97,10 % | MIT | Hugging Face |
| Xylolabs MLX 8-bit | 10,43 GB | 99,19 % | MIT | Hugging Face |

Otras alternativas de la misma categoria (agentes GUI multimodales cuantizados para local) no se han documentado en la informacion disponible.

## Limitaciones y advertencias

- El recuento de parametros de 9B proviene de la model card del modelo base y no ha sido verificado sobre los pesos cuantizados; no debe inferirse el tamano en disco ni la VRAM a partir de ese numero.
- La cuantizacion 3-bit de la misma serie fallo al leer un interruptor de Wi-Fi en una captura de Android mientras las versiones de 4, 6 y 8 bits lo hicieron correctamente; la 6-bit no es, por tanto, completamente fiel al original en tareas de percepcion fina.
- El modelo esta especializado en Android y en el formato de salida de acciones JSON etiquetadas en XML; fuera de ese contrato puede generar acciones invalidas.
- La cuantizacion solo es usable en ecosistema Apple (MLX); no hay pesos GGUF ni safetensors compatibles con `transformers` en este repositorio.
- Se corrigio un error en los nombres de tensores de vision el 22 de diciembre de 2026; las descargas anteriores a esa fecha deben repetirse.
- Riesgo de alucinacion en la descripcion del estado de la pantalla cuando la captura es de baja resolucion o contiene elementos superpuestos; no hay datos publicados sobre tasas de alucinacion.
- Sesgos conocidos y cobertura de idiomas: no disponible.
- La licencia MIT permite uso comercial sin restricciones explicitas; no obstante, el modelo se distribuye sin garantias y sin evaluaciones de seguridad publicadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-6bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-9B
- Coleccion de la familia Sico-GUI: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/sico-gui-9b-mlx-6bit/
- Repositorio mlx-vlm de Neywa Labs: https://github.com/Neywa-Labs/mlx-vlm
- Repositorio Sico en GitHub: https://github.com/microsoft/Sico
- Codigo harness Sico-GUI: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Paper de Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Publicacion de Microsoft Research sobre coevolucion: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- Benchmarks detallados de las cuantizaciones: https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-6bit/blob/main/BENCHMARKS.md
