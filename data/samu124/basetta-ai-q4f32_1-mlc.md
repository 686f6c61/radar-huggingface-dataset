# samu124/basetta-ai-q4f32_1-MLC

## Resumen

basetta-ai-q4f32_1-MLC es un ajuste fino del modelo Qwen/Qwen2.5-1.5B-Instruct, publicado por el usuario samu124, orientado a una tarea muy concreta: actuar como asistente dentro de Basetta, una aplicacion para disenar circuitos impresos (PCB) dirigida a principiantes. El modelo recibe peticiones en lenguaje natural, como "un LED azul que parpadee con la pila" o "hazlo mas rapido", y responde en JSON con las acciones que deben aplicarse sobre la placa (anadir, cambiar o eliminar un bloque).

Tecnicamente es un transformer decoder-only de 1.500 millones de parametros, heredado de Qwen2.5-1.5B-Instruct, sobre el que se ha aplicado un ajuste LoRA con aproximadamente 5.600 ejemplos propios de Basetta. Los adaptadores se han fusionado con el modelo base y los pesos se han cuantizado a 4 bits en el formato q4f32_1 de MLC, lo que da un repositorio de unos 0,9 GB.

Su relevancia practica esta en el despliegue: al estar empaquetado para MLC-LLM y WebLLM, esta pensado para ejecutarse integramente en el navegador del usuario, sin backend ni llamadas a una API externa. La licencia Apache 2.0 del modelo base se mantiene, lo que facilita su reutilizacion comercial, aunque el modelo solo declara soporte para italiano e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), ajustado con LoRA y fusionado |
| Parametros totales | 1.500 millones (1.5B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-1.5B-Instruct soporta 32.768 tokens, dato no confirmado para este ajuste) |
| Tipos de cuantizacion | 4 bits, variante q4f32_1 (formato MLC) |
| Idiomas soportados | italiano (it), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLC-LLM (compatible con WebLLM); tamano del repo 0,9 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only denso de 1.5B parametros con atencion por grupos de consultas (GQA) y normalizacion RMSNorm, que en su version original fue entrenado con un volumen amplio de tokens y posteriormente alineado mediante instrucciones. Sobre esa base, el autor aplico un ajuste LoRA con aproximadamente 5.600 ejemplos especificos de Basetta, centrados en la traduccion de instrucciones en lenguaje natural a acciones estructuradas en JSON sobre el diseno de la placa.

Tras el entrenamiento, los adaptadores LoRA se fusionaron con los pesos del modelo base y el resultado se cuantizo a 4 bits en el esquema q4f32_1 de MLC. La model card indica que para WebLLM se reutiliza la libreria ya publicada por MLC para Qwen2-1.5B-Instruct-q4f32_1, lo que implica que el grafo computacional y la configuracion de inferencia son los del modelo base y solo cambian los pesos. No se detallan en la informacion disponible los hiperparametros del entrenamiento, la composicion exacta del dataset ni si hubo etapas adicionales de RLHF o DPO mas alla del ajuste supervisado.

## Capacidades

- Generacion de texto conversacional en italiano e ingles, heredada del modelo base.
- Traduccion de instrucciones en lenguaje natural a respuestas JSON con acciones sobre la placa (anadir, cambiar o eliminar bloques).
- Interpretacion de peticiones incrementales y contextuales, como "hazlo mas rapido" o "cambia el color del LED".
- Razonamiento basico de instrucciones y seguimiento de formato estructurado, necesario para producir JSON valido.
- Ejecucion local en el navegador mediante WebLLM, sin servidor intermedio.
- No se declara soporte de tool calling generico, capacidades de agente multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Asistente de diseno de PCB para principiantes: el modelo recibe una descripcion en lenguaje natural del circuito deseado y devuelve un JSON con los bloques a insertar, modificar o eliminar, que la aplicacion Basetta aplica sobre el lienzo.
- Iteracion conversacional sobre un diseno existente: el usuario pide "hazlo mas rapido" o "cambia el LED a rojo" y el modelo interpreta la referencia al estado actual de la placa y emite la accion correspondiente.
- Prototipado educativo en el aula: al ejecutarse en el navegador via WebLLM, permite que estudiantes practiquen diseno de circuitos sin instalar software ni depender de conectividad.
- Demo o producto web sin backend de inferencia: el peso de 0,9 GB en formato MLC permite distribuirlo como activo estatico y ejecutar la inferencia en el cliente, reduciendo costes de servidor y latencia de red.
- Generacion de acciones estructuradas para automatizacion: el formato JSON de salida puede consumirse por un motor de reglas o un editor grafico que valide y aplique los cambios de forma determinista.
- Base para otros dominios con salida JSON: al estar liberado bajo Apache 2.0, sirve como punto de partida para ajustes LoRA similares en herramientas de configuracion visual, siempre que se respete el esquema de datos del nuevo dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1 GB para los pesos cuantizados a 4 bits (repo de 0,9 GB), mas el espacio de trabajo del runtime WebGPU y la cache KV.
- GPU recomendadas: cualquier GPU integrada o dedicada con soporte WebGPU estable; en el ecosistema de escritorio, tarjetas tipo RTX 3060 o superiores ofrecen margen amplio para un modelo de este tamano.
- Cabe en GPU de consumo: si, practicamente cualquier GPU de consumo reciente con WebGPU, asi como en portatiles con graficos integrados compatibles.
- Opciones de despliegue: WebLLM en navegador (via WebGPU) y MLC-LLM en local; al estar en formato MLC no es directamente compatible con llama.cpp, Ollama o vLLM sin conversion previa.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependen en gran medida de la GPU del cliente y del soporte WebGPU del navegador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| basetta-ai-q4f32_1-MLC | 1.5B | no disponible | it, en | Apache 2.0 | MLC / WebLLM |
| Qwen/Qwen2.5-1.5B-Instruct | 1.5B | 32.768 tokens (segun model card del base) | multilingue | Apache 2.0 | safetensors, GGUF, MLC y otros |
| Qwen2-1.5B-Instruct-q4f32_1 (MLC) | 1.5B | no disponible | multilingue | Apache 2.0 | MLC / WebLLM |

La comparativa se limita al modelo base y a la version MLC publicada por el equipo de MLC, ya que no se dispone de datos de rendimiento del ajuste frente a alternativas de la misma categoria. La diferencia principal frente al base es la especializacion en la tarea de Basetta y la cuantizacion a 4 bits para WebLLM; el resto de caracteristicas tecnicas se heredan.

## Limitaciones y advertencias

- El ajuste esta especializado en la tarea de Basetta; fuera de ese dominio su comportamiento puede degradarse respecto al modelo base.
- Solo declara soporte para italiano e ingles; el castellano no figura entre los idiomas soportados.
- Riesgo de alucinacion en la generacion de JSON: puede producir acciones invalidas o referencias a bloques inexistentes, por lo que la aplicacion debe validar el esquema antes de aplicar los cambios.
- No se han publicado resultados de benchmarks ni evaluaciones cuantitativas en la informacion disponible.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen2.5-1.5B-Instruct y de la libreria MLC reutilizada.
- El formato MLC limita las opciones de despliegue fuera de WebLLM y MLC-LLM; para usar llama.cpp, Ollama o vLLM seria necesaria una conversion a otro formato.
- No hay informacion sobre la composicion del dataset de entrenamiento, los hiperparametros ni posibles sesgos introducidos por los 5.600 ejemplos de Basetta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/samu124/basetta-ai-q4f32_1-MLC
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- WebLLM: https://github.com/mlc-ai/web-llm
- Libreria MLC del modelo base: https://huggingface.co/mlc-ai/Qwen2-1.5B-Instruct-q4f32_1-MLC
