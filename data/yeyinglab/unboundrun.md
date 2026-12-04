# YeyingLab/UnboundRun

## Resumen

UnboundRun es un world model (modelo del mundo) en forma de renderizador causal por difusion, desarrollado por YeyingLab, que genera video en primera persona de parkour a partir de una secuencia de observaciones whitebox (geometria y estado del motor de juego) y un unico fotograma RGB de estilo. El modelo no predice acciones ni controla agentes: actua como etapa final de renderizado, transformando el estado interno de un motor de videojuego en pixeles coherentes temporalmente.

Tecnicamente es un fine-tuning del modelo base Wan-AI/Wan2.2-TI2V-5B, un transformer de difusion texto-imagen-a-video de aproximadamente 5 mil millones de parametros. Sobre esa base, YeyingLab entrena un "student" causal que opera en bloques de cuatro fotogramas con solo dos pasos de denoising y una confirmacion limpia de la cache KV, lo que reduce drasticamente el coste de inferencia frente a un muestreo de difusion completo. La condicion de estilo se aporta con un unico frame RGB, mientras que la geometria se inyecta mediante un mecanismo de memoria guiado por visibilidad 3D.

Su relevancia actual reside en el enfoque de "whitebox conditioning": en lugar de aprender el mundo desde cero, el modelo aprovecha la informacion estructurada del motor (visibilidad, profundidad, estado de la escena) para producir video fotorrealista y temporalmente estable. El repositorio incluye los pesos finales del estudiante (stage3/dit_step500.safetensors), el VAE causal oficial de Wan2.2 y una tabla de embeddings para un prompt de escena fijo, todo bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (DiT) causal por bloques, fine-tuning de Wan2.2-TI2V-5B |
| Parametros totales | no disponible (heredados del base Wan2.2-TI2V-5B, ~5B segun el identificador) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (generacion en bloques causales de 4 fotogramas) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF/FP8 publicadas) |
| Idiomas soportados | no disponible (la condicion textual es un prompt de escena fijo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (stage3/dit_step500.safetensors); VAE en .pth (Wan2.2_VAE.pth); embeddings en .pt (text_table.pt) |

## Arquitectura y entrenamiento

El modelo es un renderizador causal construido sobre Wan2.2-TI2V-5B, un transformer de difusion para generacion de video. La innovacion principal es el regimen de inferencia: genera video en bloques de cuatro fotogramas aplicando solo dos pasos de denoising por bloque, seguidos de una confirmacion limpia de la cache KV. Esto lo convierte en un "two-step causal renderer", es decir, un estudiante destilado que aproxima el comportamiento de un modelo de difusion mas costoso manteniendo coherencia temporal entre bloques.

La condicionamiento combina dos senales: por un lado, un flujo de observaciones whitebox procedentes del motor (geometria, visibilidad 3D y estado de la escena); por otro, un unico fotograma RGB de estilo que fija la apariencia visual. El codigo de memoria guiado por visibilidad 3D reside en el repositorio fuente y consume geometria opcional del motor. El modelo se entrena con datos emparejados de entrenamiento y validacion publicados en el dataset GameCrafter-Parkour-v3. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de video en primera persona de parkour a partir de observaciones whitebox del motor y un frame de estilo RGB.
- Renderizado causal por bloques de cuatro fotogramas con solo dos pasos de denoising y confirmacion de cache KV.
- Condicionamiento whitebox: aprovecha geometria y visibilidad 3D del motor para mantener coherencia espacial.
- Transferencia de estilo visual mediante un unico fotograma RGB de referencia.
- Coherencia temporal entre bloques gracias a la cache KV persistente.
- Integracion con un prompt de escena fijo mediante embeddings precalculados (text_table.pt).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision general, audio ni modo thinking.

## Casos de uso

- Previsualizacion de niveles de parkour: el modelo renderiza video fotorrealista a partir de la geometria whitebox del motor, permitiendo a disenadores de niveles evaluar la legibilidad visual y el flujo de movimiento antes de producir assets finales.
- Prototipado rapido de videojuegos: al aceptar observaciones del motor y un frame de estilo, un estudio puede generar trailers o demos jugables con una estetica concreta sin pipeline de renderizado tradicional.
- Investigacion en world models: sirve como banco de pruebas para estudiar condicionamiento whitebox y destilacion de difusion causal, con pesos y datos emparejados publicados.
- Generacion de datos sinteticos para entrenamiento de agentes: el video generado puede alimentar modelos de percepcion o politicas de navegacion en entornos de parkour.
- Evaluacion de transferencia de estilo en video: con un solo frame de referencia se puede medir la fidelidad estilistica y la estabilidad temporal en secuencias largas.
- Demostraciones interactivas: integrado en el repositorio fuente, permite renderizar en tiempo casi real gracias a los dos pasos de denoising por bloque, adecuado para demos en ferias o presentaciones tecnicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 10.0 GB e incluye pesos del estudiante, VAE y embeddings, por lo que se requiere al menos una GPU con VRAM suficiente para cargar el DiT de ~5B parametros y el VAE causal.
- GPU recomendadas: no disponible; por el tamano del modelo base (~5B) se situa en el rango de GPUs de datacenter (A100, H100) o consumer de gama alta (RTX 4090, RTX 3090), aunque no se confirma.
- Cabe en GPU consumer: probablemente en RTX 4090/3090 por el tamano del base, pero no confirmado en la informacion disponible.
- Opciones de despliegue: el repositorio fuente (github.com/YeyingLab/UnboundRun) contiene las instrucciones de inferencia; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de difusion de video).
- Latencia y throughput: no disponibles; el diseno de dos pasos de denoising por bloque de cuatro fotogramas sugiere una latencia reducida frente a muestreo completo, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UnboundRun (YeyingLab) | ~5B (base Wan2.2-TI2V-5B) | no disponible | Video-to-video / world model parkour | Apache 2.0 | Pesos en HF |
| Wan2.2-TI2V-5B (Wan-AI) | ~5B | no disponible | Texto-imagen-a-video | no disponible en la informacion | Pesos en HF |
| Otros world models de video | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre UnboundRun y alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en parkour en primera persona; no es un generador de video general y su dominio de aplicacion es muy acotado.
- Depende de observaciones whitebox del motor (geometria y visibilidad 3D); sin esa informacion la calidad del renderizado puede degradarse.
- La condicion textual es un prompt de escena fijo mediante embeddings precalculados, por lo que no admite control textual libre.
- Riesgo de alucinacion visual y de inconsistencias temporales entre bloques, aunque la cache KV y el commit limpio mitigan este efecto.
- No se documentan sesgos conocidos ni evaluaciones de robustez; al ser un modelo de video, puede heredar sesgos del dataset GameCrafter-Parkour-v3.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Wan2.2-TI2V-5B y del VAE oficial de Wan antes de produccion.
- El repositorio no incluye el VAE (debe descargarse de Wan) ni variantes cuantizadas; el despliegue requiere seguir las instrucciones del repositorio fuente.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, por lo que su validacion por la comunidad es inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/YeyingLab/UnboundRun
- Codigo fuente e instrucciones de inferencia: https://github.com/YeyingLab/UnboundRun
- Pagina del proyecto y demos: https://yeyinglab.github.io/UnboundRun/
- Dataset de entrenamiento y validacion: https://huggingface.co/datasets/teawhite/GameCrafter-Parkour-v3
- Modelo base Wan2.2-TI2V-5B: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- VAE oficial de Wan2.2: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B/blob/921dbaf3f1674a56f47e83fb80a34bac8a8f203e/Wan2.2_VAE.pth
