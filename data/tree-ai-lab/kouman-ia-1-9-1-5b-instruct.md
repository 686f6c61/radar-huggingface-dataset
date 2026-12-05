# Tree-AI-lab/kouman-IA-1.9-1.5B-instruct

## Resumen

Kouman-IA-1.9-1.5B-instruct es un modelo de generacion de texto conversacional desarrollado por Tree-AI-lab, un laboratorio centrado en lenguas africanas. Se trata de un ajuste fino (fine-tune) del modelo google/gemma-2-2b orientado a dar soporte a dos lenguas minoritarias de Costa de Marfil: el baoule (codigo ISO bci) y el dioula (codigo ISO dyu), ademas de mantener competencia en frances e ingles. El modelo busca cubrir un hueco de cobertura linguistica en la IA generativa, donde practicamente no existen modelos abiertos con capacidad conversacional en estas lenguas.

A pesar de la denominacion "1.5B" en el nombre del repositorio, los pesos safetensors publicados suman 2.614.341.888 parametros, lo que coincide con el tamano del modelo base Gemma 2 de 2B. La discrepancia entre el nombre comercial y el recuento real de parametros es un detalle relevante a la hora de planificar el despliegue. El modelo se distribuye bajo la licencia propietaria kouman-license-1.0 y con acceso restringido (gated), por lo que es necesario aceptar condiciones en Hugging Face antes de descargarlo.

La relevancia actual del modelo radica en su enfoque: llevar capacidades conversacionales a lenguas de bajos recursos mediante ajuste fino sobre un transformer decoder-only moderno, con soporte declarado de tool calling implicito por herencia del base y un contexto que, segun el modelo de partida, se situa en torno a los 8.192 tokens. Es un caso de estudio util para investigadores interesados en adaptacion linguistica de bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de google/gemma-2-2b) |
| Parametros totales | 2.614.341.888 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el base Gemma 2 soporta 8.192 tokens) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors; el base admite cuantizacion a 8 y 4 bits) |
| Idiomas soportados | baoule (bci), dioula (dyu), frances (fr), ingles (en) |
| Licencia | kouman-license-1.0 (licencia propietaria, acceso restringido) |
| Formato de pesos | safetensors |
| Modelo base | google/gemma-2-2b |
| Tamano del repositorio | 5,3 GB |
| Pipeline | text-generation |
| Acceso | gated (requiere aceptar condiciones) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de google/gemma-2-2b, un transformer decoder-only con atencion por ventanas alternas (alternating local-global attention) y normalizacion RMSNorm, disenado originalmente por Google DeepMind. Tree-AI-lab ha realizado un ajuste fino supervisado (SFT) orientado a instrucciones y conversacion, con especial enfasis en baoule y dioula. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO; estos datos deben consultarse en la model card o en la documentacion del autor.

La innovacion principal no es arquitectonica sino linguistica: adaptar un modelo de 2B parametros a dos lenguas de bajos recursos manteniendo el rendimiento en frances e ingles. El tag `custom_code` sugiere que el repositorio incluye codigo propio para cargar el modelo, probablemente una configuracion especifica de tokenizer o una clase de modelo adaptada. No se han documentado innovaciones como decodificacion especulativa o atencion lineal mas alla de las que ya incorpora Gemma 2.

## Capacidades

- Generacion de texto conversacional multi-turno en baoule, dioula, frances e ingles.
- Razonamiento basico e instrucciones generales heredadas del modelo base Gemma 2.
- Generacion de codigo y matematicas basicas (competencia residual del base, no garantizada en lenguas africanas).
- Soporte de tool calling / function calling por herencia del formato de chat de Gemma 2 (no verificado explicitamente en esta ficha).
- Capacidad de seguir instrucciones y mantener contexto conversacional.
- Capacidades multilingues limitadas a los cuatro idiomas declarados; no se garantiza cobertura de otras lenguas africanas.
- No se declara soporte de vision, audio ni modo thinking explicito.

## Casos de uso

- Atencion al cliente en Costa de Marfil: el modelo puede gestionar conversaciones multi-turno en baoule y dioula para servicios publicos o bancarios, reduciendo la barrera linguistica frente al frances.
- Traduccion asistida baoule/dioula-frances: util como primer paso en pipelines de traduccion para contenidos administrativos o educativos, con revision humana posterior.
- Asistentes conversacionales para ONGs y proyectos de desarrollo: despliegue en entornos con recursos limitados gracias a su tamano de 2B parametros, que cabe en GPUs de consumo.
- Educacion y alfabetizacion: generacion de material didactico y respuestas en lenguas locales para plataformas de aprendizaje.
- Investigacion en linguistica computacional: modelo de referencia para estudiar tecnicas de adaptacion de LLMs a lenguas de bajos recursos.
- Prototipado rapido de aplicaciones de voz-a-texto y text-to-voice: el modelo sirve como componente de generacion de texto en sistemas de interaccion por voz en lenguas marfileñas.
- Moderacion y clasificacion de contenido: ajuste adicional sobre el modelo para tareas de clasificacion en lenguas locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 5,2 GB solo para pesos, mas overhead de activaciones y KV cache (estimacion orientativa de 6-7 GB en total).
- VRAM estimada en cuantizacion 8 bits: alrededor de 2,6 GB de pesos.
- VRAM estimada en cuantizacion 4 bits: alrededor de 1,3-1,5 GB de pesos.
- GPU recomendadas: A100, H100, L40S para produccion con alto throughput; RTX 4090, RTX 3090, RTX 4080 para inferencia en FP16.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores en FP16; en GPUs de 8 GB mediante cuantizacion a 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp (previa conversion a GGUF), Ollama (previa conversion), transformers con `custom_code` del repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada; para un modelo de 2B en una RTX 4090 se puede esperar un throughput del orden de decenas de tokens por segundo, pero no se confirma con datos del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Acceso |
|---|---|---|---|---|---|
| Kouman-IA-1.9-1.5B-instruct | 2,61B | no disponible (base: 8.192) | bci, dyu, fr, en | kouman-license-1.0 | gated |
| google/gemma-2-2b | 2,61B | 8.192 | multilingue (principalmente en) | Gemma Terms of Use | abierto |
| google/gemma-2-2b-it | 2,61B | 8.192 | multilingue | Gemma Terms of Use | abierto |
| Modelos africanos tipo AfroLM / InkubaLM | 0,1B-1B | variable | varias lenguas africanas | variable | variable |

La comparativa directa con alternativas especificas para baoule y dioula no esta disponible en la informacion proporcionada. Frente al base Gemma 2, la diferencia clave es la cobertura linguistica de las dos lenguas marfileñas, a costa de una licencia mas restrictiva y acceso gated.

## Limitaciones y advertencias

- Licencia propietaria kouman-license-1.0: es imprescindible revisar las condiciones antes de cualquier uso comercial; no es una licencia open source estandar.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede complicar la automatizacion de descargas en CI/CD.
- Discrepancia entre el nombre "1.5B" y los 2,61B parametros reales: planificar el hardware segun el recuento real, no segun el nombre.
- Riesgo de alucinacion: como todo LLM de 2B parametros, puede generar contenido incorrecto, especialmente en lenguas de bajos recursos donde los datos de entrenamiento son escasos.
- Sesgos conocidos: no documentados en la informacion proporcionada; se recomienda evaluacion especifica en dominios sensibles.
- Cobertura limitada a cuatro idiomas; no se garantiza calidad en otras lenguas africanas ni en variantes dialectales del baoule o el dioula.
- El tag `custom_code` implica que la carga del modelo requiere confiar en codigo remoto del repositorio; auditar antes de usar en produccion.
- No se dispone de informacion sobre el dataset de entrenamiento, lo que dificulta evaluar sesgos y calidad.
- El modelo base Gemma 2 tiene terminos de uso propios que pueden seguir aplicandose en cascada.

## Enlaces

- Hugging Face: https://huggingface.co/Tree-AI-lab/kouman-IA-1.9-1.5B-instruct
- Modelo base: https://huggingface.co/google/gemma-2-2b
- No se han encontrado en la informacion proporcionada enlaces adicionales a papers, blogs, repositorios o demos del autor.
