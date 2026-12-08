# PedroGilletSoares1992/pedro-rust-wasm

## Resumen

Pedro es un ajuste fino del modelo Qwen2.5-Coder-0.5B-Instruct de Alibaba Cloud, desarrollado por PedroGilletSoares1992 para una tarea muy concreta: generar pequenos programas en Rust que dibujan formas en un lienzo dentro del navegador. El modelo actua como agente de la pagina outropedro.com.br/agente/, recibiendo peticiones en ingles y devolviendo codigo Rust que se ejecuta integramente en el dispositivo del visitante mediante WebAssembly, sin enviar datos a ningun servidor.

Tecnicamente es un LoRA fusionado en los pesos base y cuantizado en GGUF de 5 bits (Q5_0, 490 MB). El modelo base tiene 630.167.424 parametros reales (0,63 mil millones) y una ventana de contexto heredada de la familia Qwen2.5, aunque el autor no documenta el limite exacto utilizado en su pipeline. El repositorio ocupa 0,5 GB.

Su relevancia es limitada y muy especifica: no es un modelo de codigo general, sino un experimento reproducible de destilacion de una tarea estrecha (generacion de "tiles" Rust para un sandbox de navegador) que corre en CPU y en WebAssembly. El propio autor lo describe como un experimento, no como un modelo de codigo de proposito general, y advierte que fuera del formato de prompt fijo (ChatML con contrato de lienzo) sus metricas no son validas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-Coder-0.5B-Instruct) |
| Parametros totales | 630.167.424 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF Q5_0 (5 bits, 490 MB); el autor indica que Q4 simple degrada el rendimiento en dibujos |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repo de 0,5 GB); el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-0.5B-Instruct, un transformer decoder-only de 0,63 mil millones de parametros especializado en codigo. Sobre esa base se aplico un ajuste fino LoRA que posteriormente se fusiono en los pesos, seguido de una cuantizacion a GGUF Q5_0. El entrenamiento se ejecuto en CPU en un runner de GitHub Actions (`.github/workflows/agente-treino.yml`), con una duracion aproximada de dos horas.

Los datos de entrenamiento consisten en programas Rust validados por el compilador, almacenados en `agente-lab/data/`; parte de ellos proviene de los repositorios MIT exercism/rust y TheAlgorithms/Rust. El pipeline incluye un contrato de prompt fijo (ChatML) con el formato del lienzo y el inicio del archivo ya escrito, definido en `agente-lab/prompt.mjs`. No se documenta el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica destacable es la orientacion a despliegue en navegador mediante wllama (llama.cpp compilado a WebAssembly), lo que permite inferencia local sin GPU.

## Capacidades

- Generacion de programas Rust de pequeno tamano que dibujan formas, patrones y animaciones simples sobre un lienzo.
- Generacion de funciones Rust con tests ocultos (evaluadas en el conjunto de medicion del autor).
- Ejecucion local en el navegador via WebAssembly (wllama), sin envio de datos del usuario a servidores.
- Soporte de conversacion multi-turno limitado al formato ChatML del contrato del lienzo.
- No soporta tool calling ni function calling de forma documentada.
- No soporta razonamiento multi-paso ni agentes generales.
- Capacidad multilingue limitada al ingles; el portugues no fue medido.
- Sin modo thinking, vision ni audio.

## Casos de uso

- Generacion de tiles Rust para el sandbox de outropedro.com.br/agente/: el modelo recibe una peticion en ingles ("un disco rojo en el centro, fondo negro") y devuelve un programa Rust que el sandbox compila y ejecuta en el navegador. Es su unico caso de uso validado.
- Demostracion de inferencia local en navegador: sirve como ejemplo reproducible de despliegue de un LLM cuantizado en WebAssembly con wllama, util para talleres y pruebas de concepto sobre privacidad por diseno.
- Generacion de funciones Rust elementales con tests: adecuado para experimentos de generacion de codigo acotada, aunque el autor advierte que no supera al modelo base en esta tarea.
- Investigacion sobre ajuste fino de bajo coste: el pipeline completo (entrenamiento en CPU, validacion por compilador, publicacion con checksums) es replicable y sirve como referencia metodologica.
- Prototipado de agentes de codigo restringidos a un DSL o contrato de prompt fijo: el modelo ilustra como especializar un modelo pequeno a una interfaz concreta.
- Evaluacion de cuantizacion: el autor documenta que Q4 simple pierde casi todo el beneficio en dibujos, lo que lo convierte en un caso de estudio sobre el impacto de la cuantizacion en tareas estrechas.

## Benchmarks y rendimiento

El autor publica una medicion sobre 56 tareas que nunca entran en los datos de entrenamiento: 32 funciones con tests ocultos y 24 programas de dibujo verificados por pixeles. Se cuenta solo la primera respuesta, en tres sorteos.

| Modelo | Funciones (de 32) | Dibujos de una idea (de 18) | Dibujos de dos ideas (de 6) | Total (de 56) |
|---|---|---|---|---|
| Modelo base sin ajuste (8 bits) | 11, 7, 11 | 2, 1, 2 | 0, 0, 0 | 13, 8, 13 |
| agente-v8 (este archivo) | 11, 12, 13 | 12, 7, 13 | 0, 0, 0 | 23, 19, 26 |

Observaciones del autor: acierta de primera en poco mas de la mitad de los dibujos de una sola idea (32 de 54); no acierta ninguno de dos ideas; en funciones comunes no supera al modelo base; al recibir el error del compilador devuelve el mismo programa en aproximadamente ocho de cada diez ocasiones (medido en la version v5). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el archivo GGUF Q5_0 ocupa 490 MB y puede ejecutarse en CPU.
- GPU recomendadas: no aplica para el caso de uso previsto; el despliegue es en CPU o en WebAssembly.
- Cabe en cualquier GPU de consumo y en navegadores modernos mediante wllama; no se han medido celulares, otros navegadores ni WebGPU.
- Opciones de despliegue: wllama (llama.cpp en WebAssembly) o llama.cpp nativo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pedro (este modelo) | 630 M | no disponible | Rust para WebAssembly en navegador | Apache-2.0 | Hugging Face, 0 descargas |
| Qwen2.5-Coder-0.5B-Instruct | 630 M | no disponible en la informacion | Codigo general | Apache-2.0 | Hugging Face (modelo base) |
| Alternativas de codigo de ~0,5 B | no disponible | no disponible | Codigo general | no disponible | no disponible |

La comparacion directa con el modelo base esta documentada en la tabla de benchmarks: el ajuste mejora sustancialmente en dibujos de una idea y no mejora en funciones comunes. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No combina dos ideas en un mismo dibujo: cero aciertos en las 6 tareas de dos ideas.
- Apenas corrige sus propios errores: ante el error del compilador devuelve el mismo programa en aproximadamente ocho de cada diez casos (medido en v5).
- En funciones Rust comunes no supera al modelo base.
- La cuantizacion a 4 bits por redondeo simple pierde casi todo el beneficio en dibujos; el autor recomienda Q5_0.
- El formato de prompt es fijo (ChatML con contrato de lienzo y comienzo de archivo); fuera de el, las metricas publicadas no son validas.
- Solo se ha medido en ingles; no se ha evaluado en portugues, celulares, otros navegadores ni WebGPU.
- Riesgo de alucinacion en codigo no validado por compilador; el pipeline de entrenamiento valida cada programa, pero la inferencia no garantiza compilacion.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Licencia Apache-2.0 permite uso comercial, pero el modelo es un experimento de tarea estrecha y no esta pensado para produccion general.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/PedroGilletSoares1992/pedro-rust-wasm
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B-Instruct
- Repositorio de entrenamiento y datos: https://github.com/onlyMeOrg/toolBox
- Pagina del agente: https://outropedro.com.br/agente/
- wllama (llama.cpp en WebAssembly): https://github.com/ngxson/wllama
- exercism/rust: https://github.com/exercism/rust
- TheAlgorithms/Rust: https://github.com/TheAlgorithms/Rust
