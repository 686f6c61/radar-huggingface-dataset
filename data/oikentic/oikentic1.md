# Oikentic/Oikentic1

## Resumen

Oikentic1 es un modelo de lenguaje causal de 1.543.714.304 parametros (1,54B) especializado en generacion de codigo y conversacion, desarrollado por Oikentic. Se distribuye como modelo ajustado por instrucciones (instruction-tuned) bajo el identificador Oikentic/Oikentic1 y deriva del modelo base Oikentic/Oikentic-Coder-1.5B. Forma parte de la familia Oikentic-Coder, que cubre tamanos de 0,5, 1,5, 3, 7, 14 y 32 mil millones de parametros.

El modelo emplea una arquitectura transformer con RoPE, SwiGLU, RMSNorm, sesgo en las proyecciones QKV y embeddings de palabras atados. Cuenta con 28 capas y una ventana de contexto completa de 32.768 tokens, lo que lo situa en un rango util para tareas de generacion de codigo con contexto extenso sin requerir hardware de gama alta. Su licencia Apache 2.0 y su tamano compacto lo hacen atractivo para despliegues en entornos con recursos limitados.

La relevancia actual del modelo radica en su equilibrio entre capacidad especializada en codigo y requisitos de infraestructura moderados. Al estar entrenado sobre 5,5 billones de tokens que incluyen codigo fuente, datos sinteticos y text-code grounding, aspira a ofrecer un rendimiento solido en generacion, razonamiento y correccion de codigo dentro de la categoria de modelos pequenos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con RoPE, SwiGLU, RMSNorm, atencion QKV con sesgo y embeddings atados |
| Parametros totales | 1.543.714.304 (1,54B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Oikentic1 es un transformer causal (decoder-only) con 28 capas. Utiliza Grouped Query Attention (GQA) con 12 cabezas para las consultas (Q) y 2 para claves y valores (KV), lo que reduce el coste de memoria en la cache KV durante la inferencia. Incorpora RoPE para el codificado posicional, activacion SwiGLU, normalizacion RMSNorm y embeddings de palabras atados, ademas de sesgo en las proyecciones QKV. El modelo cuenta con 1,31B parametros no pertenecientes a embeddings.

Segun la model card, el entrenamiento se realizo sobre 5,5 billones de tokens que incluyen codigo fuente, datos de text-code grounding y datos sinteticos. El proceso combina preentrenamiento y postentrenamiento (instrucciones), si bien no se detalla en la informacion disponible si se emplearon tecnicas especificas de RLHF o DPO. El modelo base es Oikentic/Oikentic-Coder-1.5B, del cual esta version es el ajuste por instrucciones.

## Capacidades

- Generacion de codigo en multiples lenguajes de programacion.
- Razonamiento sobre codigo y explicacion de fragmentos.
- Correccion y depuracion de codigo (code fixing).
- Generacion de texto general y conversacion multi-turno.
- Capacidades matematicas segun la model card (mantiene fortalezas en matematicas y competencias generales).
- Soporte de plantilla de chat mediante `apply_chat_template` con roles system, user y assistant.
- Compatible con text-generation-inference y endpoints compatibles.
- No se documenta soporte explicito de tool calling, function calling, agentes, vision, audio ni modo thinking en la informacion disponible.
- Capacidades multilingues limitadas al ingles segun el campo de idiomas.

## Casos de uso

- Asistente de generacion de codigo en el editor: el modelo puede completar funciones y algoritmos (por ejemplo, ordenacion rapida) a partir de una instruccion en lenguaje natural, aprovechando su contexto de 32.768 tokens para mantener el contexto del fichero abierto.
- Correccion automatica de errores en pipelines de integracion continua: dado un fragmento de codigo y un mensaje de error, el modelo puede proponer parches o correcciones, integrándose en herramientas de revision automatica.
- Chatbot de soporte tecnico para desarrolladores: con su plantilla de chat y capacidad conversacional, puede gestionar consultas multi-turno sobre APIs, sintaxis y depuracion en ingles.
- Generacion de pruebas unitarias: a partir de una funcion existente, el modelo puede redactar casos de prueba, lo que resulta util en flujos de desarrollo guiado por pruebas.
- Documentacion de codigo: puede generar docstrings y comentarios explicativos para funciones y modulos, facilitando el mantenimiento de bases de codigo.
- Educacion y tutoria en programacion: el modelo puede explicar conceptos y resolver ejercicios paso a paso, adecuado para plataformas de aprendizaje con recursos de hardware modestos.
- Prototipado rapido en local: al ser un modelo de 1,54B, puede ejecutarse en equipos de desarrollo con GPU de consumo para experimentacion sin depender de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a un blog externo para los resultados detallados de evaluacion, pero no se incluyen cifras en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo de 1,54B en precision completa (fp16) se requieren aproximadamente 3,1 GB solo para pesos, mas memoria para cache KV y activaciones.
- GPU recomendadas: no especificadas en la informacion disponible. Por tamano, el modelo es apto para GPU de consumo.
- Cabe en GPU de consumo: si, por su tamano de 1,54B; modelos como RTX 3060, RTX 4060 o superiores pueden albergarlo en fp16, y con cuantizacion en GPU con menos VRAM.
- Opciones de despliegue: transformers (recomendado version >= 4.37.0), text-generation-inference y endpoints compatibles. No se documentan otras opciones como vLLM, llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles; la model card remite a una pagina de benchmarks de velocidad externa.

## Comparativa con modelos similares

No se dispone de datos de rendimiento comparativo en la informacion proporcionada. A continuacion se comparan caracteristicas estructurales con alternativas de la misma categoria (modelos de codigo de ~1,5B), indicando "no disponible" donde no hay datos.

| Modelo | Parametros | Contexto | Licencia | Idiomas | Rendimiento |
|---|---|---|---|---|
| Oikentic1 | 1,54B | 32.768 | Apache 2.0 | en | no disponible |
| Alternativas de ~1,5B para codigo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han proporcionado datos de benchmarks ni de modelos comparables concretos en la informacion disponible, por lo que no es posible establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse principalmente con datos en ingles, puede reflejar sesgos presentes en dichos datos.
- Riesgo de alucinacion: como todo modelo generativo, puede producir codigo o explicaciones incorrectas; se recomienda validacion humana y pruebas automatizadas en produccion.
- Limitaciones de contexto o idioma: el soporte linguistico declarado es unicamente ingles, lo que limita su uso en castellano u otros idiomas. El contexto maximo es de 32.768 tokens.
- Restricciones de licencia: licencia Apache 2.0, que permite uso comercial con atribucion y sin garantias; conviene revisar el enlace de licencia indicado en la model card.
- Caveats para produccion: requiere transformers >= 4.37.0 (versiones anteriores producen un error `KeyError: 'oikentic2'`). No se documentan modos de cuantizacion ni soporte de tool calling, lo que puede limitar integraciones avanzadas.
- El modelo no dispone de datos publicados de benchmarks en la informacion proporcionada, por lo que su rendimiento real debe validarse en el caso de uso concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Oikentic/Oikentic1
- Modelo base: https://huggingface.co/Oikentic/Oikentic-Coder-1.5B
- Licencia: https://huggingface.co/Oikentic/Oikentic-Coder-1.5B-Instruct/blob/main/LICENSE
- Blog de la familia Oikentic-Coder: https://oikentic.github.io/blog/oikentic2.5-coder-family/
- GitHub: https://github.com/Oikentic/Oikentic-Coder
- Documentacion: https://oikentic.readthedocs.io/en/latest/
- Benchmarks de velocidad: https://oikentic.readthedocs.io/en/latest/benchmark/speed_benchmark.html
- Chat: https://chat.oikentic.ai/
- Paper (arXiv 2409.12186): https://arxiv.org/abs/2409.12186
- Paper (arXiv 2407.10671): https://arxiv.org/abs/2407.10671
