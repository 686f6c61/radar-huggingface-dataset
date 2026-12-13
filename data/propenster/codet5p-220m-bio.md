# propenster/codet5p-220m-bio

## Resumen

codet5p-220m-bio es un ajuste fino del modelo CodeT5+ de 220 millones de parametros desarrollado por Salesforce, adaptado por el usuario propenster al dominio del codigo bioinformatico. El modelo parte de un preentrenamiento continuado sobre codigo filtrado por criterios de bioinformatica (Biopython, pysam, scanpy, samtools, GATK, entre otros) y despues se ajusta para tres tareas concretas: generacion de codigo a partir de una firma y un docstring, resumen de funciones en una frase y completado de codigo. Resuelve el problema de que los modelos de codigo generalistas tienen poco conocimiento de APIs y convenciones especificas de bioinformatica.

Arquitectonicamente es un transformer encoder-decoder de tipo T5 (Text-to-Text Transfer Transformer), con 222.882.048 parametros y una ventana de entrada de 512 tokens. No es un modelo conversacional ni un asistente generalista: es una herramienta de generacion texto-a-texto especializada en tareas de codigo acotadas.

Su relevancia es limitada pero concreta: demuestra que un modelo pequeno (220M) puede especializarse en un nicho tecnico con un presupuesto de computo minimo (un solo NVIDIA L4) y obtener mejoras marginales sobre un control equivalente sin preentrenamiento bio. Es util como referencia para quien quiera entender el coste y el rendimiento real de un ajuste fino de dominio en codigo cientifico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (T5 / CodeT5+) |
| Parametros totales | 222.882.048 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens de entrada; hasta 384 tokens de salida en entrenamiento |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | codigo (Python, R, R Markdown, Cython, C, C++, CUDA, Rust, Shell, Java, C#, Perl, MATLAB, Stan) |
| Licencia | BSD-3-Clause |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un T5 encoder-decoder con 220M de parametros, heredado de Salesforce/codet5p-220m. El entrenamiento se realizo en dos fases. Primero, un preentrenamiento continuado con span corruption de T5 (15% de ruido, longitud media de span 3) sobre aproximadamente 600 millones de tokens de codigo bioinformatico, con entradas de 512 tokens, AdamW, learning rate maximo de 1e-4, bf16 y una sola GPU NVIDIA L4. La perdida de span corruption en codigo bio de validacion bajo de 0.662 (CodeT5+ original) a 0.501 tras esta fase.

Despues, un ajuste fino supervisado sobre 529.958 pares de tareas (75% bio o bio+ML, 12.5% ML, 12.5% general), con 64 pares por paso, learning rate 5e-5 y objetivos de hasta 384 tokens (los mas largos se descartaron, no se truncaron). Los datos proceden de bigcode/the-stack-dedup, filtrados por imports de paquetes bio (Biopython, pysam, scanpy, htslib, BioPerl, Bioconductor, rust-bio), llamadas a herramientas CLI bio (samtools, bwa, GATK) o vocabulario bio intensivo. El codigo solo de ML se limito al 25% del codigo bio y se mezclo un 15% de codigo general. Se eliminaron archivos con avisos de copyleft (GPL, AGPL, LGPL, MPL, EPL, CC BY-SA) y se descontaminaron archivos solapados con problemas de BioCoder y repositorios de soluciones de Rosalind. El total tras limpieza es de aproximadamente 1.120 millones de tokens, con division train/validacion/test por repositorio.

## Capacidades

- Generacion de codigo bioinformatico a partir de una firma de funcion y un docstring, en formato de prompt "Generate <lenguaje>:\n<descripcion>\n<firma>".
- Resumen de funciones en una sola frase (docstring automatico) mediante el prefijo "Summarize <lenguaje>:".
- Completado de codigo tras un prefijo dado, con el prefijo "Complete <lenguaje>:".
- Soporte de 14 lenguajes, con fuerte predominio de Python y presencia menor de R, C, C++, Rust, Java, Shell, Perl, MATLAB y Stan.
- Conocimiento implicito de APIs y convenciones de bioinformatica (Biopython, pysam, scanpy, samtools, GATK).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni modo thinking.
- No tiene capacidades de vision, audio ni dialogo multi-turno.
- Capacidades multilingues limitadas al codigo; no se documenta soporte de lenguaje natural mas alla de docstrings en ingles.

## Casos de uso

- Generacion de utilidades bioinformaticas: el modelo puede producir funciones cortas (calculo de contenido GC, parseo de archivos FASTA/FASTQ, filtrado de lecturas) a partir de una firma y un docstring, adecuado para prototipado rapido en scripts de analisis.
- Documentacion automatica de pipelines existentes: dado el codigo de una funcion bio, genera un docstring de una frase que puede incorporarse a la documentacion del repositorio, util en proyectos con poca cobertura documental.
- Completado asistido en editores: integrado como modelo de autocompletado en entornos como VS Code o Jupyter, sugiere las siguientes lineas tras un prefijo de codigo bio, con latencia baja por su tamano reducido.
- Estandarizacion de scripts de analisis: ayuda a reescribir fragmentos de codigo bio ad-hoc hacia el uso de APIs de Biopython o pysam, aunque el resultado requiere revision.
- Generacion de esqueletos de codigo para cursos y tutoriales: util para producir ejemplos docentes de funciones bio comunes que luego un instructor valida y corrige.
- Filtrado y clasificacion de codigo bio: al estar entrenado en este dominio, puede emplearse como componente en pipelines de deteccion o etiquetado de codigo bioinformatico, aunque no se documenta esta capacidad de forma explicita.
- Traduccion entre lenguajes del dominio: potencialmente puede adaptar fragmentos entre Python y R para tareas bio, si bien R esta infrarrepresentado (menos del 1% de los datos bio) y la calidad es limitada.

## Benchmarks y rendimiento

Resultados en pares de test retenidos de repositorios no vistos en entrenamiento (1.000 pares bio por tarea, decodificacion greedy). El modelo de control se ajusto sobre los mismos pares partiendo del CodeT5+ original, sin preentrenamiento bio.

| Tarea | Metrica | Este modelo | Control |
|---|---|---|---|
| Generacion | edit similarity | 0.486 | 0.483 |
| Generacion | BLEU (tokens de codigo) | 18.4 | 18.6 |
| Generacion | chrF | 30.9 | 30.8 |
| Resumen | ROUGE-L | 0.261 | 0.256 |
| Resumen | BLEU | 9.3 | 8.7 |
| Completado | first-line exact match | 0.233 | 0.222 |
| Completado | edit similarity | 0.419 | 0.418 |

Segun el bootstrap pareado al 95% reportado por el autor, solo el resumen muestra una mejora clara frente al control; generacion y completado no presentan diferencias significativas.

En BioCoder Rosalind (253 problemas, tests ocultos, salida exacta): pass@1 (greedy) 0.000, pass@10 0.004, con 1 problema resuelto de 253. Los prompts se convirtieron al formato del modelo y se limitaron a 10 segundos, por lo que no son directamente comparables con el paper de BioCoder.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 0,5 GB para los pesos (222M parametros), mas overhead de activaciones y tokenizador; en la practica cabe en cualquier GPU consumer con 2 GB o mas.
- En cuantizacion de 8 bits o 4 bits (via bitsandbytes o similar) el modelo ocupa menos de 0,3 GB, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU moderna; el autor entreno con una sola NVIDIA L4. Funciona en RTX 3060, RTX 4060, RTX 4090, A100, H100 y en CPU para inferencia de baja carga.
- Cabe holgadamente en GPU consumer, incluidas integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers (referencia), text-generation-inference (el tag lo indica), vLLM (compatible con T5 en algunas versiones), llama.cpp no soporta T5 de forma nativa. Ollama no esta soportado.
- Latencia y throughput: no se publican mediciones. Por el tamano, se espera latencia de decenas de milisegundos por generacion corta en GPU moderna y throughput alto en lote, pero son estimaciones no verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| codet5p-220m-bio | 222M | 512 tokens | Generacion, resumen y completado de codigo bio | BSD-3-Clause | Hugging Face |
| Salesforce/codet5p-220m | 220M | 512 tokens | Generacion y resumen de codigo general | BSD-3-Clause | Hugging Face |
| codet5p-770m (Salesforce) | 770M | 512 tokens | Generacion y resumen de codigo general | BSD-3-Clause | Hugging Face |
| BioCoder (modelos especializados) | variable (1B+) | variable | Generacion de codigo bio | variable | Hugging Face / paper |

El modelo se posiciona como una alternativa ligera y especializada frente a CodeT5+ generalista, con mejoras marginales en resumen bio y sin diferencias claras en generacion y completado. Frente a modelos mas grandes como BioCoder, su rendimiento en resolucion de problemas algoritmicos es muy inferior (1 de 253 en Rosalind), pero su coste de despliegue es orders of magnitude menor.

## Limitaciones y advertencias

- Modelo pequeno (220M) y contexto corto (512 tokens de entrada): los docstrings largos se recortan conservando inicio y fin, lo que puede perder informacion relevante.
- Sin contexto de proyecto: no conoce las clases y metodos propios del repositorio, por lo que genera llamadas a APIs plausibles pero inexistentes.
- Muy debil en resolucion de problemas algoritmicos: en BioCoder Rosalind resolvio 1 de 253 problemas (pass@10 aproximado de 0,4%); la mayoria de intentos entran en bucles, omiten imports o no abordan el problema.
- R esta infrarrepresentado (menos del 1% de los datos bio), por lo que la calidad en ese lenguaje es baja.
- El codigo generado no esta revisado: debe testearse antes de usarse en produccion.
- Riesgo de alucinacion en APIs y funciones: puede inventar nombres de funciones o parametros de librerias bio.
- Sesgos derivados del corpus: The Stack contiene codigo de repositorios publicos con licencias permisivas, lo que puede infrarrepresentar practicas de empresas y codigo propietario.
- Licencia BSD-3-Clause permite uso comercial, pero los datos de entrenamiento provienen de The Stack y estan sujetos a sus terminos de uso; conviene revisar la procedencia de archivos concretos.
- No soporta tool calling, agentes ni razonamiento multi-paso, lo que limita su integracion en flujos agenticos.
- No se documentan cuantizaciones oficiales ni resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/propenster/codet5p-220m-bio
- Modelo base bio (preentrenamiento continuado): https://huggingface.co/propenster/codet5p-220m-bio-base
- Modelo base original: https://huggingface.co/Salesforce/codet5p-220m
- Paper de CodeT5+ (Wang et al., 2023): https://arxiv.org/abs/2305.07922
- Dataset The Stack deduplicado: https://huggingface.co/datasets/bigcode/the-stack-dedup
- Herramienta "Am I in The Stack?": https://huggingface.co/spaces/bigcode/in-the-stack
- Paper de BioCoder (referencia para la evaluacion Rosalind): no disponible en la informacion proporcionada
