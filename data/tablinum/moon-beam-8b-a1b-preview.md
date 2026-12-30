# tablinum/Moon-Beam-8B-A1B-Preview

## Resumen

Moon-Beam 8B-A1B (Preview) es un modelo de lenguaje de tipo mixture of experts (MoE) desarrollado por tablinum como ajuste fino del modelo base inclusionAI/Ling-3.0-tiny. Cuenta con 8.000 millones de parametros totales, de los cuales aproximadamente 1.000 millones se activan por token, y una ventana de contexto de 131.072 tokens. Su rasgo distintivo es que esta entrenado para responder a partir de pasajes que le proporciona una "biblioteca" externa consultable mediante una herramienta de busqueda integrada en el bucle de inferencia.

El modelo esta orientado a tareas de razonamiento con modo "thinking" activado por defecto, soporte de tool calling y generacion de texto en ingles. Su relevancia practica estriba en la mejora medida al usar la biblioteca: en SimpleQA pasa de 30 aciertos sobre 1.000 preguntas con la biblioteca cerrada a 601 aciertos con ella abierta, y en EngramBench pasa del 12,1 % al 86,5 %. Los pesos se publican en BF16 bajo licencia MIT y el repositorio pesa 16,4 GB.

El modelo se publica como vista previa y el propio autor remite a una version posterior (Moon-Beam 1.5) con mejoras en pensamiento, autoverificacion y cuantizaciones GGUF de 1 bit.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts (MoE) con codigo personalizado; tag de arquitectura `bailing_hybrid` |
| Parametros totales | 8B (aprox.) |
| Parametros activos | Aproximadamente 1B por token |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | Pesos publicados en BF16; existe una build GGUF separada (tablinum/Moon-Beam-8B-A1B-GGUF) con variantes de 1 bit (Lite-Beam) segun la model card |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo Hugging Face); GGUF en repo derivado |

## Arquitectura y entrenamiento

Moon-Beam 8B-A1B es un transformer de tipo mixture of experts derivado por fine-tuning de inclusionAI/Ling-3.0-tiny. La model card indica que los pesos publicados son los completos en BF16, con 8B parametros totales y unos 1B activos por token, y que el codigo del modelo viaja en el propio repositorio (requiere `trust_remote_code` y Transformers 4.57). El tag de arquitectura es `bailing_hybrid`.

El entrenamiento esta orientado a "engram"-style retrieval: el modelo aprende a responder usando pasajes que una biblioteca externa (dataset tablinum/tablinum-3, 6,6 GB por defecto) suministra via una herramienta de busqueda. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. Si se documenta el soporte de modo "thinking" activado por defecto (desactivable con `enable_thinking=False`) y de tool calling, asi como una comparativa contra el modelo base en 11 pruebas de razonamiento donde Moon-Beam 1 supera a Ling-3.0-tiny.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat propia.
- Modo "thinking" (etiquetas think internas) activado por defecto, desactivable por parametro del chat template o por `chat_template_kwargs` en la API.
- Razonamiento matematico: resultados publicados en GSM8K, GSM8K-Platinum y MATH-500 por encima del modelo base.
- Tool calling / function calling, con integracion especifica de una herramienta de busqueda sobre una biblioteca externa de pasajes.
- Razonamiento de tipo retrieval-augmented generation ("engram"): respuestas condicionadas a los pasajes recuperados de la biblioteca.
- Soporte de proxy de inferencia (terrabeam) con `--library-tool`, `--keep-reasoning` y memoria a largo plazo (`--memory long-term`).
- Capacidades multilingues: limitadas al ingles segun la model card.
- No se declaran capacidades de vision, audio ni generacion de imagen.

## Casos de uso

- Preguntas factuales con evidencia externa: sirviendo el modelo con la biblioteca abierta, se puede usar como motor de QA documental donde cada respuesta se apoya en pasajes recuperados; el salto medido en SimpleQA (30 a 601 aciertos sobre 1.000) lo hace adecuado para dominios con corpus propio indexado.
- Asistente de consulta sobre tablas y bases de datos internas: en EngramBench (503 preguntas sobre las tablas de la propia biblioteca) el modelo pasa del 12,1 % al 86,5 % con la biblioteca activa, lo que lo hace viable para consulta estructurada sobre catalogos propietarios.
- Razonamiento matematico asistido: con 98,10 % en GSM8K-Platinum y 86,00 % en MATH-500, es utilizable en tutoria o resolucion de problemas con verificacion paso a paso via modo thinking.
- Agentes con uso de herramientas: el soporte de tool calling y el bucle de razonamiento multi-paso permiten integrarlo como agente que decide cuando consultar la biblioteca y cuando responder con conocimiento propio.
- Despliegue en hardware de consumo via GGUF: la build GGUF y las cuantizaciones agresivas (1 bit) permiten ejecutar el modelo en portatiles y equipos sin GPU de datacenter usando llama.cpp u Ollama, gestionando la biblioteca con terrabeam.
- Servicio de inferencia en produccion con vLLM o SGLang: el repo soporta `vllm serve ... --max-model-len 131072` con proxy terrabeam delante, adecuado para aplicaciones que requieren contexto largo (131K tokens) y trazabilidad de las fuentes recuperadas.
- Escenarios de memoria a largo plazo: el proxy terrabeam ofrece `--memory long-term`, util para asistentes conversacionales que deben recordar informacion entre sesiones.

## Benchmarks y rendimiento

| Prueba | Preguntas | Ling-3.0-tiny | Moon-Beam 1 |
|---|---:|---:|---:|
| GSM8K-Platinum | 1.209 | 97,77 % | 98,10 % |
| GSM8K | 1.319 | 94,92 % | 95,53 % |
| MATH-500 | 500 | 84,40 % | 86,00 % |
| AIME 2024 | 30 | no disponible | no disponible (dato truncado en la informacion) |
| SimpleQA (biblioteca cerrada) | 1.000 | no disponible | 30 |
| SimpleQA (biblioteca abierta) | 1.000 | no disponible | 601 |
| EngramBench (biblioteca cerrada) | 503 | no disponible | 12,1 % |
| EngramBench (biblioteca abierta) | 503 | no disponible | 86,5 % |
| AA-Omniscience (biblioteca cerrada) | 200 | no disponible | 10,5 % |
| AA-Omniscience (biblioteca abierta) | 200 | no disponible | 28,0 % |

La model card indica que Moon-Beam 1 supera a Ling-3.0-tiny en las 11 pruebas de razonamiento evaluadas; solo se muestran en el extracto las cuatro primeras filas de esa tabla. No se han publicado en la informacion disponible resultados de MMLU ni HumanEval.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita en la informacion proporcionada. Los pesos BF16 del repo ocupan 16,4 GB, lo que implica del orden de 16-20 GB de VRAM para inferencia en BF16 con overhead, pero el dato no esta confirmado por el autor.
- GPU recomendadas: no disponible. La model card no especifica GPUs; menciona vLLM y SGLang para servido y una build GGUF para ejecucion local en macOS, Linux y Windows.
- GPU de consumo: no confirmado. La existencia de GGUF con cuantizaciones de 1 bit sugiere viabilidad en hardware de consumo, pero no se detalla que tarjetas concretas.
- Opciones de despliegue: vLLM (`vllm serve tablinum/Moon-Beam-8B-A1B --trust-remote-code --max-model-len 131072`), SGLang, Transformers 4.57 con `trust_remote_code`, GGUF via llama.cpp/Ollama y proxy terrabeam.
- Latencia y throughput: no disponibles.
- Nota: la libreria por defecto que descarga terrabeam ocupa 6,6 GB y la Wikipedia opcional 33,6 GB, con requerimientos de disco adicionales.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---:|---|
| Moon-Beam 8B-A1B (Preview) | 8B | ~1B | 131.072 | MIT | Hugging Face (BF16 y GGUF) |
| inclusionAI/Ling-3.0-tiny (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Moon-Beam 1.5 8B-A1B (Preview) | 8B | ~1B | no disponible | no disponible | Hugging Face |

El modelo base Ling-3.0-tiny es el unico punto de comparacion directo con datos publicados en la informacion disponible, y queda por debajo en GSM8K-Platinum, GSM8K y MATH-500. Moon-Beam 1.5 es la version sucesora recomendada por el autor. No hay datos suficientes para comparar con otras familias MoE de tamano equivalente.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se documenta analisis de sesgos.
- Riesgo de alucinacion: alto sin la biblioteca (30 aciertos de 1.000 en SimpleQA con la biblioteca cerrada frente a 601 con ella abierta). El rendimiento real depende criticamente de que la biblioteca este activa y de su calidad.
- Idioma: solo ingles. No hay soporte declarado de castellano.
- Contexto: la ventana es de 131.072 tokens, pero la eficacia con pasajes recuperados depende de la herramienta de busqueda y del proxy terrabeam.
- Licencia: MIT, permisiva para uso comercial, con la obligacion habitual de preservar el aviso de copyright.
- Codigo personalizado: requiere `trust_remote_code=True` en Transformers y el paquete terrabeam (pip/instalador remoto) para el flujo recomendado, lo que implica confiar en codigo de terceros en produccion.
- Version de vista previa: existe una version mas reciente (Moon-Beam 1.5) con pensamiento un 31 % mas corto, mejor autoverificacion y GGUF de 1 bit corregidos; se desaconseja fijar la Preview para nuevos despliegues sin evaluar 1.5.
- Dependencia de infraestructura: la instalacion recomendada ejecuta scripts remotos (`install.sh`, `install.ps1`) y descarga una biblioteca de 6,6 GB; el proxy anade un salto de red adicional (puerto 8090).
- Dato de parametros: Hugging Face advierte que el recuento de parametros no esta verificado; las cifras de 8B y 1B activo provienen de la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-Preview
- Build GGUF: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-GGUF
- Biblioteca (dataset): https://huggingface.co/datasets/tablinum/tablinum-3
- Resultados evaluados: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-GGUF/tree/main/stats
- Script de evaluacion Engram: https://huggingface.co/datasets/tablinum/tablinum-3/blob/main/code/engram_eval.py
- Version sucesora: https://huggingface.co/tablinum/Moon-Beam-1.5-8B-A1B
- Terrabeam (repositorio): https://github.com/chadstthomas-svg/terrabeam
- Terrabeam v0.7.5: https://github.com/chadstthomas-svg/terrabeam/releases/tag/v0.7.5
- Modelo base: inclusionAI/Ling-3.0-tiny (en Hugging Face)
