# nickto/Qwen2.5-Coder-3B-AWQ-Pile-Q4_0-NPU2

## Resumen

Qwen2.5-Coder-3B-AWQ-Pile-Q4_0-NPU2 es una cuantizacion especifica del modelo Qwen2.5-Coder-3B de Alibaba Cloud, publicada por el usuario nickto y optimizada para ejecutarse en la NPU XDNA 2 de los procesadores AMD Ryzen AI 300 (o posteriores) mediante el runtime FastFlowLM (FLM). No es un modelo nuevo: es un artefacto de despliegue que transforma los pesos originales para que funcionen de forma util en hardware de NPU, un terreno donde las cuantizaciones estandar suelen degradarse.

El problema que resuelve es concreto. Una cuantizacion Q4_0 convencional de este modelo sobre FLM apenas alcanza un 5,3 % de pass@1 en la tarea SAFIM de control, lo que la hace inservible para autocompletado de codigo. El autor aplica escalado AWQ calibrado sobre el dataset Pile antes de cuantizar, convierte los pesos al formato q4nx de FLM y reordena los bytes, consiguiendo recuperar buena parte de la precision del modelo original en ese runtime.

El modelo esta pensado exclusivamente para rellenado de codigo (fill-in-the-middle, FIM) y no para chat general: incorpora una plantilla de chat de paso directo para que los prompts FIM lleguen sin envolver y anade los tokens FIM a los identificadores de fin de secuencia. Con 3.000 millones de parametros y un repositorio de 2,6 GB, es un artefacto ligero y muy especializado, distribuido bajo licencia de investigacion de Qwen (uso no comercial).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), cuantizado a Q4_0 con escalado AWQ y formato q4nx de FLM |
| Parametros totales | 3.000 millones (modelo base Qwen2.5-Coder-3B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_0 con AWQ (calibrado sobre el Pile), empaquetado en q4nx |
| Idiomas soportados | no disponible (el modelo base es multilingue, pero no se detalla en esta ficha) |
| Licencia | qwen-research (Qwen Research License Agreement); uso no comercial |
| Formato de pesos | q4nx (formato propietario de FastFlowLM), reempaquetado en orden de bytes de FLM |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-Coder-3B, un transformer decoder-only denso de la familia Qwen2.5, entrenado por Alibaba Cloud para tareas de codigo. Esta publicacion no entrena nada nuevo: parte de los pesos del modelo base y aplica un pipeline de cuantizacion. Primero realiza escalado AWQ (activation-aware weight quantization) calibrado sobre el dataset Pile, despues cuantiza a Q4_0 con `llama-quantize --pure`, convierte el resultado al formato q4nx de FLM y lo reempaqueta en el orden de bytes que espera el runtime.

Hay dos modificaciones funcionales ademas de la cuantizacion. Por un lado, los tokens FIM (identificadores 151659-151664) se anaden a los identificadores de fin de secuencia, de modo que una completacion termina donde debe terminar el fragmento intermedio. Por otro, se instala una plantilla de chat de paso directo que evita que el runtime envuelva el prompt, permitiendo que las marcas FIM lleguen intactas al modelo. El autor no detalla el volumen de tokens de entrenamiento ni la composicion del dataset del modelo base, y no se reporta RLHF ni DPO en esta publicacion.

## Capacidades

- Rellenado de codigo (fill-in-the-middle): capacidad principal y practicamente exclusiva de esta build, con soporte de los tokens `fim_prefix`, `fim_suffix` y `fim_middle`.
- Generacion de codigo en lenguajes de programacion habituales, heredada del modelo base Qwen2.5-Coder-3B.
- Razonamiento sobre codigo y finalizacion de funciones a partir de contexto parcial.
- No soporta de forma fiable conversacion general: la plantilla de chat es de paso directo y no envuelve los mensajes.
- Soporte de tool calling / function calling: no disponible en esta build (el modelo base lo soporta, pero aqui no se documenta).
- Capacidades de agente y razonamiento multi-paso: no disponibles en esta build.
- Capacidades multilingues: no documentadas en esta ficha.

## Casos de uso

- Autocompletado inline en editores de codigo sobre portatiles con Ryzen AI: el modelo esta disenado para responder a prompts FIM en local, sin GPU dedicada, aprovechando la NPU XDNA 2. Es el escenario para el que se construyo y el unico realmente validado.
- Asistentes de codigo en IDE con requisitos de privacidad: al ejecutarse en la NPU del equipo, el codigo no sale del portatil, lo que encaja en entornos con politicas estrictas de confidencialidad.
- Rellenado de huecos en plantillas y scaffolding: completar cuerpos de funcion, firmas o bloques repetitivos a partir de un prefijo y un sufijo dados.
- Prototipado de plugins de editor (VS Code, Neovim, JetBrains) que consuman la API compatible con OpenAI que expone `flm serve` en el puerto local.
- Investigacion sobre cuantizacion en NPU: el artefacto y su repositorio asociado sirven para estudiar como el escalado AWQ recupera precision frente a Q4_0 puro en hardware NPU.
- Docencia y experimentacion con hardware AMD: permite montar un entorno de inferencia local de bajo consumo para practicas de IA generativa de codigo.
- Evaluacion comparativa de runtimes: util para contrastar FLM frente a llama.cpp con los mismos pesos en tareas FIM.

## Benchmarks y rendimiento

Resultados SAFIM pass@1 en porcentaje (control / block / api), segun la model card:

| Build | Runtime | pass@1 (control / block / api) |
|---|---|---|
| Este modelo (AWQ + Q4_0, q4nx) | FLM | 54,7 / 39,5 / 65,5 |
| Los mismos pesos (GGUF) | llama.cpp | 56,4 / 42,0 / 64,5 |
| F16 sin cuantizar | llama.cpp | 60,7 / 47,8 / 67,4 |
| Q4_0 sin AWQ | FLM | 5,3 / 3,9 / 18,1 |

El dato clave es la diferencia entre Q4_0 con y sin AWQ sobre FLM: pasar de 5,3 a 54,7 en control demuestra que el escalado AWQ es lo que hace viable esta build. Frente a los mismos pesos en llama.cpp, la perdida es pequena (1,7 puntos en control, 2,5 en block). Frente a F16 sin cuantizar, la brecha es mayor pero asumible para autocompletado.

## Requisitos de hardware

- NPU AMD Ryzen AI con XDNA 2 (serie Ryzen AI 300 o posterior). Es un requisito estricto: el modelo no funciona en otros aceleradores.
- FLM instalado de forma nativa; probado unicamente con FLM 1.0.11.
- No se incluyen kernels: reutiliza los kernels estandar de FLM para Qwen2.5-3B (`Qwen2.5-3B-Instruct-NPU2`), que deben estar disponibles en el sistema.
- VRAM estimada: no aplica en el sentido habitual; el modelo corre en la NPU y el repositorio ocupa 2,6 GB en disco.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas por esta build; para esos entornos conviene usar los pesos GGUF o safetensors del modelo base.
- Despliegue: `flm serve` con la configuracion descrita, o registro manual copiando la carpeta a `~/.config/flm/models/` y enlazando los xclbins.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-Coder-3B-AWQ-Pile-Q4_0-NPU2 (este) | 3B | no disponible | FIM en NPU AMD | qwen-research | Hugging Face |
| Qwen2.5-Coder-3B (base) | 3B | no disponible en esta ficha | Codigo general, safetensors | qwen-research | Hugging Face |
| Mismos pesos en GGUF (referencia del autor) | 3B | no disponible | FIM en llama.cpp | qwen-research | Hugging Face |
| Q4_0 sin AWQ sobre FLM | 3B | no disponible | FIM en NPU (degradado) | qwen-research | Referencia interna del autor |

La comparativa relevante es interna al ecosistema de esta build: frente al modelo base sin cuantizar pierde entre 6 y 8 puntos de pass@1, y frente a la variante GGUF en llama.cpp queda practicamente a la par, con la ventaja de ejecutarse en NPU y no en CPU/GPU.

## Limitaciones y advertencias

- Licencia qwen-research: uso exclusivamente no comercial. Cualquier despliegue en produccion comercial requiere revisar los terminos y probablemente negociar con Alibaba Cloud.
- Disenado solo para FIM: no es un modelo de chat ni de razonamiento general; usarlo fuera de ese modo dara resultados pobres.
- Dependencia de hardware muy especifica: requiere NPU XDNA 2 y FLM 1.0.11; no hay soporte para GPU, CPU ni otros runtimes.
- Dependencia de kernels externos: reutiliza los de `Qwen2.5-3B-Instruct-NPU2`; si esos kernels cambian o desaparecen, la build deja de funcionar.
- Riesgo de alucinacion y de completaciones incorrectas: como todo modelo de codigo, puede generar codigo sintacticamente valido pero semanticamente erroneo; la cuantizacion Q4_0 agrava ligeramente este riesgo frente a F16.
- Sesgos: no documentados en la informacion proporcionada; hereda los del modelo base.
- Idiomas: no documentados en esta ficha; el modelo base es multilingue pero la build no lo verifica.
- Contexto: no disponible; no se debe asumir la ventana del modelo base sin comprobarla.
- El autor solo probo FLM 1.0.11; otras versiones pueden romper la compatibilidad de formato o de kernels.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nickto/Qwen2.5-Coder-3B-AWQ-Pile-Q4_0-NPU2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B/blob/main/LICENSE
- FastFlowLM: https://fastflowlm.com
- Instalador flm-add: https://pypi.org/project/flm-add/
- Repositorio del pipeline: https://gitlab.com/nickto/fim-in-flm
- Commit de referencia: https://gitlab.com/nickto/fim-in-flm/-/tree/84a5df9
- Resultados y callejones sin salida: https://gitlab.com/nickto/fim-in-flm/-/blob/84a5df9/FINDINGS.md
- Blog del autor: https://blog.nickto.net/2026-11-17-get-inline-suggestions-from-a-model-on-an-amd-npu/
- SAFIM: https://github.com/gonglinyuan/safim
