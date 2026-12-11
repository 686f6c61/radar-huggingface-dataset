# zouinkhim/nucleo-onnx-web

## Resumen

Nucleo ONNX web es un conjunto de grafos ONNX exportados desde el modelo Nucleo, una red neuronal para prediccion de estructura de ARN desarrollada en el marco del proyecto Nucleo (RNA-Structure-AI-HHMI) y publicada tras la evaluacion CASP con pesos de la version v1.0.3 bajo licencia Apache 2.0. El repositorio, alojado por el usuario zouinkhim, no contiene un modelo de lenguaje ni un sistema generativo: es un empaquetado experimental y temporal de tres subgrafos (trunk, diffusion y confidence) pensado para ejecutar inferencia de estructura de ARN directamente en el navegador mediante onnxruntime-web.

La relevancia de esta publicacion es fundamentalmente practica: demuestra que un pipeline de prediccion estructural de macromoleculas puede comprimirse hasta unos 141-190 MB mediante cuantizacion por canal a 6 u 8 bits, frente a los 1,7 GB de los ficheros fp32, y ejecutarse en un entorno web sin backend dedicado. El repositorio ocupa 2,9 GB e incluye tanto los pesos completos como las variantes cuantizadas y sus ficheros de layout.

Se trata de un artefacto de despliegue, no de un modelo entrenado de nuevo, y su alcance es muy limitado: las formas de los grafos estan fijadas para un unico objetivo (ARN 9EBP de 81 nucleotidos y 1.734 atomos), por lo que no es una herramienta general de prediccion de estructura. El propio autor advierte de que la ubicacion es temporal y de que los ficheros fp16 aun no han sido verificados numericamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para prediccion de estructura de ARN (Nucleo, post-CASP), exportada como tres grafos ONNX: trunk (un recycle), diffusion (un paso de denoising) y confidence |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de 81 nucleotidos y 1.734 atomos (objetivo 9EBP) |
| Tipos de cuantizacion | fp32, fp16 (no verificada numericamente), int8 por canal (q8) e int6 por canal (q6) |
| Idiomas soportados | no aplica (modelo biologico, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`.onnx.gz`), pesos cuantizados en `.bin.gz` con fichero de layout `.json`; variantes fp32 y fp16 |

## Arquitectura y entrenamiento

El modelo subyacente, Nucleo, es una red de prediccion de estructura de ARN publicada por el grupo RNA-Structure-AI-HHMI tras su participacion en CASP, con pesos de la release v1.0.3. La arquitectura se organiza en tres etapas que el repositorio exporta como grafos independientes: un trunk que procesa la representacion de la secuencia y aplica un ciclo de reciclado (recycle), un modulo de difusion que ejecuta un paso de denoising para generar coordenadas atomicas, y un cabezal de confianza que estima la calidad de la prediccion. Esta separacion en grafos permite ejecutar el pipeline por etapas en el navegador, reutilizando el trunk entre pasos de difusion.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o ajuste por preferencias, ya que la model card solo documenta el proceso de exportacion y no el entrenamiento. La innovacion tecnica destacable de este repositorio no esta en el modelo sino en el empaquetado: la cuantizacion por canal (una escala por canal) a 8 y 6 bits reduce el peso descargable de 1,7 GB a 190 MB y 141 MB respectivamente, y la pagina web reconstruye los pesos fp32 a partir de los ficheros binarios comprimidos y del layout JSON antes de ejecutar los grafos.

## Capacidades

- Prediccion de estructura tridimensional de ARN a partir de secuencia, mediante trunk, difusion y estimacion de confianza.
- Inferencia en navegador con onnxruntime-web, sin necesidad de servidor ni GPU dedicada en el cliente.
- Ejecucion por etapas: el grafo trunk puede reciclarse y el de difusion aplicarse paso a paso.
- Estimacion de confianza de la estructura predicha mediante el grafo confidence.
- Variantes ligeras para descarga reducida (q8 y q6) con reconstruccion de pesos en el cliente.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Demostracion interactiva de prediccion de estructura de ARN en una pagina web: el visitante carga una secuencia compatible y el navegador ejecuta los grafos ONNX sin enviar datos a un servidor, lo que resulta adecuado por la cuantizacion q6/q8 y la ausencia de backend.
- Prototipado de visualizacion estructural en entornos educativos: al fijar el objetivo 9EBP de 81 nucleotidos, sirve para ilustrar como se genera una estructura atomica y como se estima su confianza en un curso de bioinformatica estructural.
- Validacion de pipelines ONNX en el navegador: util para comprobar que la exportacion fp32 coincide con el modelo PyTorch en ONNX Runtime antes de migrar a produccion.
- Evaluacion de estrategias de cuantizacion: comparar q8 (190 MB) y q6 (141 MB) frente a fp32 (1,7 GB) en terminos de fidelidad estructural y tiempo de carga en el cliente.
- Integracion en visores de moleculas basados en web: los grafos de confianza y difusion pueden alimentar visores tipo Mol* o NGL para inspeccionar la prediccion sin infraestructura de servidor.
- Pruebas de concepto de inferencia cientifica en el borde: sirve como referencia para equipos que quieran llevar modelos biologicos a WebAssembly o a entornos sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente indica que los ficheros fp32 coinciden con el modelo PyTorch en ONNX Runtime y que los ficheros fp16 no han sido verificados numericamente; no se aportan metricas de precision estructural (RMSD, TM-score, lDDT) ni de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el objetivo de diseno es ejecucion en navegador mediante onnxruntime-web, tipicamente sobre CPU o WebGPU del cliente.
- GPU recomendadas: no aplica para el caso de uso previsto (navegador); para ejecucion en servidor con ONNX Runtime se podria usar cualquier GPU compatible con CUDA, pero no se documentan requisitos.
- Cabe en GPU de consumo: si, en la medida en que el pipeline esta pensado para ejecutarse en el navegador; las variantes q6 y q8 reducen la descarga a 141 MB y 190 MB.
- Opciones de despliegue: onnxruntime-web (previsto), ONNX Runtime en servidor, y potencialmente otros runtimes compatibles con ONNX; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/entrada | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Nucleo ONNX web (este repositorio) | Prediccion de estructura de ARN, exportacion ONNX | no disponible | Fija: 81 nt, 1.734 atomos | Apache 2.0 | ONNX, bin cuantizado | Hugging Face, experimental y temporal |
| Nucleo (modelo original, RNA-Structure-AI-HHMI) | Prediccion de estructura de ARN | no disponible | No disponible | Apache 2.0 | PyTorch | GitHub del proyecto |
| AlphaFold 3 | Prediccion de estructura de proteinas y complejos | no disponible | No disponible | Codigo abierto con restricciones de uso | no disponible | Publicacion y repositorio oficial |

La comparacion con AlphaFold 3 es solo contextual: cubre proteinas y complejos, no ARN aislado, y su licencia y disponibilidad difieren. No se dispone de datos de rendimiento comparables entre Nucleo y alternativas de prediccion de estructura de ARN en la informacion proporcionada.

## Limitaciones y advertencias

- Formas fijas: los grafos solo aceptan un objetivo concreto (ARN 9EBP, 81 nucleotidos, 1.734 atomos); no generalizan a otras secuencias sin reexportar.
- Repositorio temporal: el autor indica explicitamente que es una ubicacion de staging y que se movera.
- Los ficheros fp16 no estan verificados numericamente; solo los fp32 se han comprobado contra el modelo PyTorch en ONNX Runtime.
- La cuantizacion q6 y q8 introduce perdida de fidelidad no cuantificada en la model card.
- Sin datos de sesgo, alucinacion o limitaciones idiomaticas aplicables, al no ser un modelo de lenguaje.
- Licencia Apache 2.0 permite uso comercial, pero el modelo subyacente y los pesos originales deben verificarse en el repositorio oficial de Nucleo antes de un uso en produccion.
- No apto para produccion sin validacion previa: es una demostracion experimental y no se documentan pruebas de robustez, latencia ni precision estructural.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zouinkhim/nucleo-onnx-web
- Proyecto Nucleo (GitHub): https://github.com/RNA-Structure-AI-HHMI/nucleo
