# vultr/Mistral-Small-4-119B-2603-GGUF

## Resumen

Mistral Small 4 119B 2603 es un modelo de lenguaje multimodal de tipo Mixture-of-Experts (MoE) desarrollado por Mistral AI. Con 119.000 millones de parametros totales y aproximadamente 6.500 millones activos por token, unifica capacidades de seguimiento de instrucciones, razonamiento y generacion de codigo en un unico sistema. Su arquitectura hibrida combina modos de razonamiento dinamicos, comprension de vision y tool calling agentico con salidas estructuradas.

Este repositorio concreto, publicado por Vultr, contiene cuantizaciones GGUF del modelo base `mistralai/Mistral-Small-4-119B-2603`. Se trata de cuantizaciones hibridas: en lugar de aplicar una precision uniforme a toda la red, cada capa recibe una precision elegida a partir de una puntuacion de importancia medida, de modo que los bits se asignan donde mas afectan a la salida. Esto permite ejecutar un modelo de 119B en entornos con llama.cpp manteniendo una calidad cercana al original.

El modelo soporta hasta 256K tokens de contexto, un vocabulario de 131.072 tokens y 24 idiomas, y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial. Es relevante para desarrolladores que necesitan un modelo grande con capacidades multimodales y agenticas desplegable en infraestructura propia mediante llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | mistral4, Mixture-of-Experts (MoE) |
| Parametros totales | 118.972.826.624 (~119B) |
| Parametros activos | ~6.5B por token |
| Longitud de contexto | hasta 256K tokens |
| Tipos de cuantizacion | GGUF con cuantizacion hibrida por capa (precisiones seleccionadas por importancia medida) |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn (24 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

Datos arquitectonicos adicionales: 36 capas, hidden size de 4.096, 32 cabezas de atencion, 128 expertos con 4 seleccionados por token, vocabulario de 131.072 tokens.

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer de tipo Mixture-of-Experts con 36 capas y 128 expertos, de los cuales se activan 4 por token, lo que resulta en aproximadamente 6.5B parametros activos sobre un total de 119B. El hidden size es de 4.096 y dispone de 32 cabezas de atencion. La arquitectura se etiqueta como "mistral4" y es de naturaleza hibrida y multimodal, integrando comprension de vision junto con el procesamiento de texto.

La model card describe el modelo como un sistema que unifica instruccion, razonamiento y codigo, con modos de razonamiento dinamicos y soporte de tool calling agentico con salidas estructuradas. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion de este repositorio, realizada por Vultr, es hibrida: asigna precision por capa segun una puntuacion de importancia medida, optimizando la relacion calidad/tamano frente a una cuantizacion uniforme.

## Capacidades

- Generacion de texto y seguimiento de instrucciones en 24 idiomas.
- Razonamiento con modos dinamicos, incluyendo etiquetas think para modos de razonamiento extendido.
- Generacion de codigo.
- Comprension de vision (modelo multimodal).
- Tool calling y function calling con salidas estructuradas.
- Capacidades agenticas y razonamiento multi-paso.
- Soporte multilingue amplio: ingles, frances, aleman, espanol, portugues, italiano, japones, coreano, ruso, chino, arabe, persa, indonesio, malayo, nepalí, polaco, rumano, serbio, sueco, turco, ucraniano, vietnamita, hindi y bengali.
- Orientado a sistemas de IA de alto rendimiento en produccion.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a sus hasta 256K tokens de ventana, manteniendo el hilo de la conversacion y el historial del cliente.
- Generacion de codigo en produccion: soporta tool calling y salidas estructuradas, lo que permite integrarlo en pipelines de CI/CD para generacion de tests, revision de parches o autocompletado contextual.
- Agentes autonomos multi-paso: sus capacidades agenticas y de razonamiento dinamico permiten construir flujos que planifican, invocan herramientas y verifican resultados de forma iterativa.
- Analisis de documentos con vision: al ser multimodal, puede procesar imagenes y documentos escaneados junto con texto para extraccion de informacion y resumenes.
- Asistencia multilingue: con 24 idiomas soportados, es adecuado para plataformas de traduccion, localizacion o soporte global sin necesidad de modelos separados por idioma.
- Razonamiento sobre bases de codigo extensas: la ventana de 256K tokens permite cargar repositorios o modulos completos para tareas de comprension y refactorizacion.
- Despliegue en infraestructura propia: las cuantizaciones GGUF permiten ejecutar el modelo con llama.cpp en servidores propios, sin depender de APIs externas, algo relevante para requisitos de privacidad y cumplimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio GGUF ocupa 286,8 GB, por lo que la inferencia requiere almacenamiento y memoria en ese orden de magnitud segun la cuantizacion elegida.
- GPU recomendadas: para el conjunto completo de pesos en precision alta se requieren multiples aceleradores de gran memoria (A100/H100 de 80 GB en configuracion multi-GPU). Las cuantizaciones mas agresivas reducen el requisito, pero no se detallan en la informacion disponible los tamanos por variante.
- GPU de consumo: no disponible si alguna variante concreta cabe en GPU de consumo; depende de la cuantizacion, que no se especifica por archivo.
- Opciones de despliegue: llama.cpp (formato nativo de este repositorio), y por extension los runners compatibles con GGUF como Ollama o servidores basados en llama.cpp. El tag `endpoints_compatible` sugiere compatibilidad con endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada. Al ser MoE con ~6.5B parametros activos, el coste computacional por token es menor que el de un modelo denso de 119B, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Mistral Small 4 119B 2603 (este) | 119B | ~6.5B | 256K | Apache 2.0 | GGUF |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de rendimiento ni de especificaciones de modelos alternativos que permitan una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; como todo modelo entrenado con datos web, es probable que herede sesgos de esos datos.
- Riesgo de alucinacion: no se cuantifica en la informacion disponible; debe asumirse el riesgo habitual en modelos generativos, especialmente en tareas de razonamiento factual.
- Limitaciones de contexto o idioma: aunque soporta 256K tokens y 24 idiomas, no se detalla el rendimiento relativo por idioma ni la degradacion con contextos muy largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de la cuantizacion concreta.
- Caveats para produccion: el tamano del repositorio (286,8 GB) y la ausencia de benchmarks publicados en esta ficha obligan a validar el modelo en el caso de uso concreto antes de desplegarlo. La cuantizacion hibrida puede introducir diferencias de calidad respecto al modelo original que no estan cuantificadas en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/vultr/Mistral-Small-4-119B-2603-GGUF
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-4-119B-2603
- Licencia Apache 2.0: https://huggingface.co/datasets/choosealicense/licenses/blob/main/markdown/apache-2.0.md
- Vultr: https://www.vultr.com/
