# ShuaiAnwo/pore-cnn

## Resumen

PORE CNN es un repositorio de modelos convolucionales publicados por el usuario ShuaiAnwo en Hugging Face, orientado a la reconstruccion de senales de nanoporos (nanopore signal reconstruction). No es un modelo de lenguaje: es un banco de 23 variantes de CNN (con objetivos "apple" y "stone") y 468 checkpoints archivados, todos ellos compartiendo un unico `modeling.py` en la raiz del repositorio mediante codigo personalizado (`trust_remote_code=True`).

El modelo recibe como entrada una senal preprocesada en coma flotante de forma `[B, L]` o `[B, 1, L]` y devuelve una reconstruccion `[B, 1, L]`, ademas de la perdida y metricas de reconstruccion. Incluye encoder y decodificador de forma de onda, pero no incluye cuantizacion FSQ ni cabezal de basecalling, por lo que su proposito es la reconstruccion de la senal, no la transcripcion a secuencias.

Su relevancia actual es limitada fuera del nicho de procesado de senal de nanoporos: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, no declara licencia ni idiomas, y el propio autor advierte que las metricas publicadas (MSE macro historico por grupo) no son comparables con metricas de basecalling como Identity o Accuracy. El tamano del repositorio es de 2,8 GB, repartidos entre 23 directorios de modelo y sus checkpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (redes convolucionales 1D con 3 o 5 capas, kernels y strides variables por variante) |
| Parametros totales | no disponible (el repositorio indica una dimension de embedding/canal de 768, pero no el recuento total) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (campo de recepcion RF de 27 a 105 muestras segun variante) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor indica verificacion en FP32) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors (con `config.json` por directorio y `modeling.py` personalizado en la raiz) |

## Arquitectura y entrenamiento

La arquitectura es una CNN pura de 1D con dos profundidades: variantes `d3` (tres capas convolucionales, por ejemplo kernels `[5, 5, 19]`) y variantes `d5` (cinco capas, con combinaciones como `[5, 5, 9, 9, 5]`, `[5, 5, 5, 9, 9]` o `[5, 5, 5, 5, 11]`). Los strides varian por variante y determinan el campo de recepcion (RF), que va de 27 a 105 muestras. La dimension de canal es 768 en todas las variantes segun la nomenclatura (`c768`). El modelo expone `model.encode(signal)`, que devuelve `[B, 768, T]`, y la llamada directa `model(signal)`, que devuelve la reconstruccion `[B, 1, L]`, la perdida y `reconstruction_metrics`.

El entrenamiento se realizo sobre senales de nanoporos con dos objetivos de forma de onda distintos, etiquetados "apple" y "stone", que el autor advierte que no deben compararse entre si. Todos los checkpoints por defecto se seleccionan en `global_step=18000`, independientemente de si el schedule de entrenamiento termino ahi; existe ademas un schedule independiente de 100000 pasos para `cnn51_apple_d3s4c768rf27`. El autor indica que se excluyeron del repositorio el estado del optimizador, los logs, las senales crudas, las rutas de servidor y las credenciales, y que los metadatos de entrenamiento y hashes de origen se conservan en registros de auditoria locales. No se menciona RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Reconstruccion de senales de nanoporos: entrada `[B, L]` o `[B, 1, L]` en el dominio numerico de entrenamiento, salida `[B, 1, L]`.
- Extraccion de representaciones internas mediante `model.encode(signal)`, con salida `[B, 768, T]`.
- Calculo de perdida y metricas de reconstruccion en la propia llamada al modelo.
- 23 variantes de CNN con distintos kernels, strides y campos de recepcion (RF de 27 a 105).
- 468 checkpoints archivados para evaluacion o ajuste fino posterior.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni capacidades multilingues.
- No incluye cabezal de basecalling ni cuantizacion FSQ.
- El modelo no interpreta el dtype de almacenamiento ni aplica multiplicador de almacenamiento: la senal debe estar en el dominio numerico de entrenamiento.

## Casos de uso

- Reconstruccion y denoising de senales de nanoporos: usar `model(signal)` para obtener una version reconstruida de la senal cruda preprocesada, lo que permite estudiar la fidelidad del pipeline antes de un basecalling independiente.
- Preprocesado para pipelines de basecalling: emplear `model.encode(signal)` para extraer representaciones `[B, 768, T]` que alimenten un cabezal de transcripcion desarrollado por separado, ya que el repositorio no incluye ese cabezal.
- Comparativa de arquitecturas convolucionales: las 23 variantes con distintos kernels, strides y RF permiten evaluar el compromiso entre campo de recepcion y error de reconstruccion (MSE macro por grupo) en un mismo protocolo.
- Ajuste fino sobre datos propios de un laboratorio: cargar un checkpoint archivado concreto (`checkpoints/checkpoint-<N>`) y continuar el entrenamiento con senales propias, aprovechando que se conservan 468 checkpoints intermedios.
- Reproduccion de experimentos: fijar la revision a un commit SHA y cargar el checkpoint exacto para reproducir resultados de reconstruccion en auditorias internas.
- Investigacion de schedules de entrenamiento: comparar el schedule estandar de 20000 pasos con el schedule de 100000 pasos disponible para `cnn51_apple_d3s4c768rf27`.

## Benchmarks y rendimiento

El unico dato cuantitativo publicado es el MSE macro historico por grupo (media no ponderada sobre 15 grupos de validacion de reconstruccion en el paso 18000). El autor advierte explicitamente que estos valores no son Identity ni Accuracy de basecalling y que solo deben compararse dentro del mismo objetivo ("apple" o "stone") y protocolo.

| Variante | RF | MSE macro historico |
|---|---:|---:|
| cnn57_apple_d5s6c768rf29 | 29 | 4,72060073e-05 |
| cnn54_apple_d5s3c768rf29 | 29 | 4,94763991e-05 |
| cnn75_stone_d5s6c768rf27 | 27 | 6,19815445e-05 |
| cnn72_stone_d5s3c768rf27 | 27 | 6,23697676e-05 |
| cnn54_stone_d5s3c768rf29 | 29 | 7,18456935e-05 |
| cnn58_apple_d5s3c768rf53 | 53 | 8,15401218e-05 |
| cnn65_apple_d5s6c768rf105 | 105 | 0,000208912802 |
| cnn52_stone_d3s5c768rf27 | 27 | 0,000201565288 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; el repositorio completo ocupa 2,8 GB, pero cada checkpoint individual es una fraccion de ese total. Con dimension de canal 768 y profundidades de 3 a 5 capas, un checkpoint individual deberia caber holgadamente en GPU de consumo, aunque no se publica el recuento de parametros.
- GPU recomendadas: no disponible. Por el tamano del repositorio y la naturaleza convolucional del modelo, cualquier GPU con unos pocos GB de VRAM deberia ser suficiente para un checkpoint individual.
- Cabe en GPU de consumo: previsiblemente si, aunque el autor no publica requisitos minimos.
- Opciones de despliegue: carga mediante `transformers` (`AutoModel.from_pretrained` con `subfolder` y `trust_remote_code=True`), entorno verificado con torch 2.6.0 y transformers 4.51.2. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de reconstruccion de senales de nanoporos, y el propio autor restringe la comparacion al ambito interno de sus variantes "apple" y "stone".

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni respuestas; cualquier expectativa de uso conversacional es incorrecta.
- No incluye cabezal de basecalling ni cuantizacion FSQ: la salida es una senal reconstruida, no una secuencia de nucleotidos.
- Las metricas publicadas (MSE macro historico) no son comparables con Identity o Accuracy de basecalling y solo son validas dentro del mismo objetivo y protocolo.
- Los objetivos "apple" y "stone" usan formas de onda distintas: no deben compararse entre si.
- Requiere `trust_remote_code=True` y un `modeling.py` personalizado, lo que implica ejecutar codigo del autor; conviene auditar ese archivo antes de usarlo en produccion.
- La senal de entrada debe estar en el dominio numerico de entrenamiento; el modelo no interpreta el dtype de almacenamiento ni aplica multiplicador.
- Licencia no declarada: no hay autorizacion explicita para uso comercial.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no aplica en el sentido habitual, pero si existe riesgo de reconstrucciones erroneas fuera de la distribucion de entrenamiento.
- Repositorio con 0 descargas y 0 likes: no hay evidencia publica de validacion por terceros.
- El autor recomienda fijar la revision a un commit SHA para resultados reproducibles.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ShuaiAnwo/pore-cnn
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
