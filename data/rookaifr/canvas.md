# rookaifr/canvas

## Resumen

Canvas es una distribucion GGUF publicada por el usuario rookaifr sobre los pesos cuantizados Q1_0 de Bonsai 27B de Prism ML, un modelo de 26.895.998.464 parametros derivado de Qwen3.6-27B. El autor no ha reentrenado ni modificado los pesos: el aporte consiste en un system prompt embebido en la plantilla de chat Jinja del GGUF, un lanzador para Windows con GPU NVIDIA y un script de instalacion que descarga el runtime de llama.cpp aportado por Prism ML.

El objetivo es ofrecer un asistente de programacion conversacional, conciso y de ejecucion local en equipos de escritorio, aprovechando una cuantizacion de 1 bit que reduce el repo a 7,6 GB. Es relevante para desarrolladores que quieren inferencia local de un modelo de ~27B sin infraestructura de servidor, siempre que su cliente respete el formato prism-b12397-30256a2 de llama.cpp y la plantilla embebida.

La ficha se limita a lo documentado en el repositorio: no hay model card tecnica del modelo base, ni datos de entrenamiento, benchmarks o idiomas declarados en esta publicacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.6-27B; detalles no disponibles) |
| Parametros totales | 26.895.998.464 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 4096 tokens en el lanzador Canvas (capacidad maxima del modelo base no disponible) |
| Tipos de cuantizacion | Q1_0 (formato de Prism ML), GGUF |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un unico archivo, Canvas.gguf, 7,6 GB de repo) |

## Arquitectura y entrenamiento

Canvas no introduce cambios en los pesos: es una capa de configuracion sobre Bonsai 27B Q1_0 de Prism ML, que a su vez se basa en Qwen3.6-27B. La unica modificacion es la plantilla de chat del GGUF, donde se ha incrustado el system prompt con la personalidad por defecto del asistente. El script `Setup.ps1` descarga y verifica el runtime x64 CUDA 12.4 del release `prism-b12397-30256a2` de llama.cpp de PrismML-Eng, y `Canvas.cmd` lanza la conversacion con 4096 tokens de contexto y el modo de razonamiento desactivado.

No se ha realizado entrenamiento adicional ni ajuste fino, y no hay informacion sobre el dataset, el numero de tokens de preentrenamiento, tecnicas de alineacion (RLHF, DPO) ni innovaciones de atencion del modelo base. El SHA-256 del archivo `Canvas.gguf` documentado es `ed37748d75f168b35ecce9edb022036a07251cd7f5a236eb9d47b0305e0b393d`.

## Capacidades

- Generacion de texto conversacional en ingles segun la plantilla de chat orientada a ayuda de programacion concisa (el prompt esta redactado en ingles).
- Asistencia de programacion y explicaciones tecnicas breves, segun el system prompt incrustado.
- Conversacion multi-turno mediante el formato de chat Jinja del GGUF.
- Compatibilidad con endpoints (`endpoints_compatible`) y clientes que usan la plantilla embebida.
- Modo de razonamiento desactivado por defecto en el lanzador (el modelo base puede tener etiquetas think, pero Canvas las desactiva).
- No se documentan tool calling, uso de agentes, vision, audio ni capacidades multilingues especificas.

## Casos de uso

- Asistente de programacion local en Windows: el lanzador `Canvas.cmd` arranca llama.cpp con el prompt de ayuda a la programacion, ideal para consultas de codigo sin enviar datos a la nube.
- Revision y explicacion de fragmentos de codigo en el escritorio: con 4096 tokens de contexto se pueden pegar funciones o clases medianas para obtener resumenes concisos.
- Prototipado sin GPU de gran VRAM: el GGUF Q1_0 de 7,6 GB permite ejecutar un modelo de ~27B en equipos con 8-12 GB de VRAM, algo inviable con cuantizaciones de 8 o 16 bits.
- Entornos con restricciones de privacidad: al ejecutarse 100% localmente tras la instalacion, es adecuado para codigo propietario que no puede salir de la maquina.
- Integracion en pipelines de desarrollo internos: al ser compatible con endpoints y con el runtime de llama.cpp, puede exponerse como servidor local para herramientas de edicion.
- Aprendizaje y experimentacion con cuantizacion de 1 bit: util para evaluar la calidad real de los modelos Q1_0 en tareas de programacion comparandolos con cuantizaciones superiores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el archivo GGUF pesa aproximadamente 7,6 GB, por lo que se necesita alrededor de 8 GB de VRAM para cargar los pesos completos y algo mas para la cache KV con 4096 tokens.
- GPU recomendadas: el setup documentado apunta a Windows x64 con GPU NVIDIA y runtime CUDA 12.4; modelos como RTX 3060 12 GB, RTX 4070 o superiores encajan en el presupuesto de memoria.
- GPU de consumo: si cabe en GPUs NVIDIA de 8-12 GB; no se documenta funcionamiento en CPU ni en GPU AMD o Apple.
- Opciones de despliegue: llama.cpp en la version fork de Prism ML (`prism-b12397-30256a2`), con lanzador propio `Canvas.cmd`; otros runners que no soporten Q1_0 de Prism ML no serviran.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| rookaifr/canvas | 26,9 B | 4096 en lanzador | Q1_0 (GGUF) | Apache 2.0 | Distribucion con prompt y lanzador Windows |
| prism-ml/Bonsai-27B-gguf | ~27 B (base) | No disponible | Q1_0 (GGUF) | No disponible en esta publicacion | Modelo base sin prompt de personalidad |
| Qwen3.6-27B | ~27 B | No disponible | Multiples | No disponible | Modelo original sobre el que se basa Bonsai |

La comparativa se limita a los modelos enlazados en el repositorio; no hay datos de rendimiento publicados para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Es una redistribucion sin reentrenamiento: la calidad depende integramente de Bonsai 27B Q1_0 y de la cuantizacion a 1 bit, que suele degradar tareas de razonamiento y codigo frente a cuantizaciones de mayor precision.
- La personalidad solo se aplica si el cliente respeta la plantilla Jinja embebida; clientes en modo raw completion o que sobreescriban la plantilla la perderan.
- El contexto por defecto es de solo 4096 tokens, insuficiente para repositorios o conversaciones largas; habria que modificar el lanzador y verificar si el modelo base soporta mas.
- No se documentan idiomas soportados; el system prompt esta en ingles y el rendimiento en castellano no esta verificado.
- La licencia Apache 2.0 se declara en el repo, pero el autor remite a LICENSE.txt y NOTICE.txt de Prism ML, por lo que conviene revisar las condiciones del modelo base antes de uso comercial.
- El repo no declara evaluaciones de seguridad, sesgos ni tasas de alucinacion.
- Dependencia de un fork concreto de llama.cpp (prism-b12397-30256a2) y de CUDA 12.4 en Windows; sin ese runtime, el modelo no se puede ejecutar con el lanzador incluido.
- El modelo tiene 0 likes y 1385 descargas en el momento de la consulta, por lo que la comunidad no lo ha validado ampliamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rookaifr/canvas
- Modelo base: https://huggingface.co/prism-ml/Bonsai-27B-gguf
- Release de llama.cpp de Prism ML: https://github.com/PrismML-Eng/llama.cpp/releases/tag/prism-b12397-30256a2
