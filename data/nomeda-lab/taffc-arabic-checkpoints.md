# nomeda-lab/taffc-arabic-checkpoints

## Resumen

`nomeda-lab/taffc-arabic-checkpoints` es un repositorio de checkpoints asociados al articulo *Adaptive WavLM-HuBERT Fusion Mechanism for Cross-Lingual Speech Emotion Recognition: English-to-Arabic Transfer Learning*, enviado a IEEE TAFFC en fase de revision mayor. No es un modelo unico, sino una coleccion de 473 ficheros que documentan experimentos de reconocimiento de emociones en voz (SER) en arabe, con distintas configuraciones de encoder (WavLM, HuBERT, emotion2vec), estrategias de fusion (gate adaptativo, cross-attention) y regimenes de inicializacion (transferencia desde ingles o entrenamiento desde cero). De los 473 ficheros, 136 corresponden a modelos finales y 229 son estados intermedios descartables que ocupan 183 GB del total de 638,6 GB del repositorio.

El modelo resuelve un problema concreto: la transferencia cross-lingue de SER desde ingles hacia arabe, un idioma con recursos anotados limitados. La propuesta tecnica central es un mecanismo de fusion con compuerta softmax por muestra que combina representaciones de WavLM y HuBERT, evaluado sobre los corpus arabes BAVED y EYASE. Su relevancia actual es metodologica: publica tanto los modelos finales como el arbol completo de experimentos (barridos de hiperparametros con Optuna, ablaciones de arquitectura, multiples semillas), lo que permite reproducir y auditar los resultados del articulo.

El repositorio tiene 0 descargas y 1 like, fue creado el 18 de septiembre de 2026 y actualizado el 10 de octubre de 2026. La licencia figura como `other` sin texto adicional en la model card, y no se declaran idiomas soportados en los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoders SSL de voz (WavLM, HuBERT, emotion2vec) con cabeza de clasificacion y mecanismo de fusion (gate adaptativo o cross-attention) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en PyTorch `.pth`, sin versiones cuantizadas) |
| Idiomas soportados | arabe (entrenamiento y evaluacion); inicializacion desde ingles en los runs `Eng` |
| Licencia | other |
| Formato de pesos | PyTorch `.pth` (checkpoints de entrenamiento, no safetensors ni GGUF) |

## Arquitectura y entrenamiento

La arquitectura combina dos encoders auto-supervisados de voz, WavLM y HuBERT, mediante un mecanismo de fusion con compuerta softmax calculada por muestra (`Fusion`), comparado frente a una fusion por cross-attention (`CrossAttn`) y frente a cada encoder por separado (`WavLM`, `HuBERT`). Como tercer encoder independiente se incluye emotion2vec (`E2V`). Sobre las representaciones fusionadas se aplica una cabeza de clasificacion de emociones; en la variante `_Frozen` el encoder permanece congelado y solo se entrena una cabeza lineal.

Los regimenes de entrenamiento se codifican en el nombre del directorio: `Eng` indica inicializacion desde el checkpoint entrenado en ingles (transferencia), mientras que `Scr` indica entrenamiento desde cero con solo pre-entrenamiento SSL. Los runs `HPO_*` entrenan y evaluan siempre sobre arabe, aunque el prefijo `Eng` aluda a la inicializacion y no a los datos. Los corpus empleados son BAVED y EYASE, bien por separado (`_BAVED`, `_EYASE`) o combinados cuando no aparece sufijo. El ajuste de hiperparametros se realizo con Optuna (`trial<N>_BEST_uar<X>.pth`) y se ejecutaron multiples semillas (`5seeds`, `seed<N>`). La metrica de seleccion visible en los nombres de fichero es UAR (unweighted average recall). No se dispone de datos sobre numero de tokens, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Clasificacion de emociones en voz (speech emotion recognition) sobre audio en arabe.
- Transferencia cross-lingue desde un modelo inicializado en ingles hacia datos arabes.
- Fusion de dos encoders SSL (WavLM + HuBERT) con compuerta adaptativa por muestra.
- Ablaciones de arquitectura: encoder unico (WavLM, HuBERT), fusion por cross-attention, y encoder alternativo emotion2vec.
- Evaluacion en dos corpus arabes (BAVED y EYASE) por separado o combinados.
- Modo linear probe con encoder congelado (`_Frozen`).
- No soporta generacion de texto, tool calling, agentes, vision ni audio generativo: es un modelo discriminativo de clasificacion.

## Casos de uso

- Analisis de emociones en llamadas de atencion al cliente en arabe: el modelo clasifica el estado emocional del hablante a partir del audio, lo que permite enrutar llamadas o priorizar casos con tono negativo en centros de contacto de habla arabe.
- Investigacion en transferencia cross-lingue: los checkpoints `Eng` frente a `Scr` permiten comparar directamente el efecto de inicializar desde ingles en un idioma de bajos recursos, util para replicar o extender el articulo.
- Reproduccion de resultados de IEEE TAFFC: el `MANIFEST.csv` y los ficheros `FINAL_BEST_seed<N>.pth` permiten regenerar las cifras publicadas semilla a semilla.
- Ablaciones controladas de fusion de encoders: los runs `Fusion`, `CrossAttn`, `WavLM`, `HuBERT` y `E2V` sirven para estudiar que aporta cada componente en un mismo pipeline de datos.
- Evaluacion comparativa de corpus: los runs con sufijo `_BAVED`, `_EYASE` y sin sufijo permiten medir el impacto de entrenar con un corpus frente a combinar ambos.
- Seleccion de arquitectura para produccion: los modelos finales pueden servir como punto de partida para un clasificador de emociones en arabe, congelando el encoder (`_Frozen`) si se necesita un despliegue ligero con solo una cabeza lineal.
- Auditoria de experimentos: el arbol de directorios y el manifiesto documentan barridos de Optuna y estados intermedios, util para revisiones de articulos o para depurar resultados anomales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona la metrica UAR codificada en algunos nombres de fichero (`uar<X>.pth`), sin valores numericos concretos ni comparaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al ser checkpoints de encoders SSL de voz (WavLM/HuBERT, tipicamente cientos de millones de parametros) mas cabeza de clasificacion, la inferencia es ligera en comparacion con LLM, pero no hay datos de tamano por fichero.
- GPU recomendadas: no disponible. El entrenamiento de los encoders SSL y los barridos de Optuna sobre multiples semillas requieren GPU de datacenter (A100/H100) por el volumen de experimentos, pero no se especifica.
- Cabe en GPU consumer: no disponible; no se detalla el tamano de cada checkpoint.
- Opciones de despliegue: los pesos estan en PyTorch `.pth`; no hay versiones GGUF, ONNX ni integracion con vLLM, llama.cpp, Ollama o TGI. El despliegue requeriria cargar los `.pth` con PyTorch y el codigo de inferencia del articulo.
- Latencia y throughput: no disponible.
- Almacenamiento: el repositorio completo ocupa 638,6 GB, de los cuales 183 GB son estados intermedios descartables; conviene descargar solo los ficheros marcados como "keep" en `MANIFEST.csv`.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| taffc-arabic-checkpoints | SER arabe, fusion WavLM+HuBERT | no disponible | no disponible | other | Hugging Face, 638,6 GB |
| WavLM (encoder base) | SSL de voz generico | no disponible | no disponible | no disponible | Hugging Face |
| HuBERT (encoder base) | SSL de voz generico | no disponible | no disponible | no disponible | Hugging Face |
| emotion2vec | SSL de voz para emociones | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada, por lo que la comparativa se limita a la naturaleza y disponibilidad de cada componente.

## Limitaciones y advertencias

- El repositorio no es un modelo listo para usar: contiene 473 ficheros de experimentos, con nombres de directorio que reflejan el arbol del servidor de computo y no la semantica del modelo. Es imprescindible leer `MANIFEST.csv` antes de descargar.
- 183 GB corresponden a estados intermedios descartables (`training_resume`, `trial`, `epoch`); descargar el repo completo es innecesario y costoso.
- La licencia es `other` sin texto explicito en la model card: es necesario consultar el articulo o contactar con los autores antes de cualquier uso comercial.
- El modelo esta entrenado y evaluado solo en arabe (con inicializacion en ingles); no hay evidencia de generalizacion a otros idiomas.
- No se declaran idiomas soportados en los metadatos de Hugging Face.
- Al ser un modelo discriminativo de clasificacion emocional, no admite generacion, tool calling ni agentes.
- No hay datos publicados de sesgos, tasas de error por dominio ni robustez ante ruido o acentos; riesgo de alucinacion no aplica, pero si el de sobreajuste a los corpus BAVED y EYASE.
- No se proporciona codigo de inferencia en la informacion disponible; habria que obtenerlo del articulo o del repositorio de los autores.
- El pipeline no esta definido en Hugging Face (`pipeline: no disponible`), por lo que no se puede cargar con `pipeline()` sin configuracion manual.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nomeda-lab/taffc-arabic-checkpoints
- Manifiesto de checkpoints: https://huggingface.co/nomeda-lab/taffc-arabic-checkpoints/blob/main/MANIFEST.csv
- Articulo de referencia: *Adaptive WavLM-HuBERT Fusion Mechanism for Cross-Lingual Speech Emotion Recognition: English-to-Arabic Transfer Learning*, IEEE TAFFC (en revision mayor; sin DOI disponible)
