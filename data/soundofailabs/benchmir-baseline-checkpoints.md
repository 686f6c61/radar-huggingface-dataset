# SoundOfAILabs/benchmir-baseline-checkpoints

## Resumen

BenchMIR baseline checkpoints es una coleccion de puntos de control (checkpoints) preentrenados publicada por SoundOfAILabs como material de referencia del articulo BenchMIR. No se trata de un modelo unico, sino de un repositorio que agrupa seis artefactos distintos: tres variantes de MusicBERT (97,0 M de parametros), un modelo MuseTok (43,7 M de parametros en codificador y cuantizador) y un modelo JEPA (53,7 M de parametros en el codificador de contexto), ademas de una conversion de los pesos oficiales de MusicBERT publicados por Microsoft.

El problema que resuelve es de reproducibilidad en la investigacion sobre recuperacion de informacion musical (MIR, Music Information Retrieval): el repositorio expone los pesos exactos, las recetas de entrenamiento y los hashes SHA-256 de cada ejecucion, de modo que otros investigadores pueden reproducir las filas de la tabla comparativa del articulo BenchMIR. Todos los modelos entrenados por los autores se preentrenaron sobre el corpus filtrado de MuseScore en codificacion Octuple, con aproximadamente 890,7 mil secuencias de entrenamiento y una particion 98/1/1 por hash de contenido con semilla 42.

Es relevante ahora porque pone a disposicion publica, bajo licencia MIT, tanto las lineas base como las variantes descartadas o defectuosas (por ejemplo, una ejecucion con decaimiento L2 acoplado en Adam), lo que permite auditar el efecto de decisiones de optimizacion sobre el rendimiento final. El tamano del repositorio es de 6,1 GB y no incluye ninguna model card con especificaciones de inferencia ni resultados de benchmarks mas alla de la tabla de configuraciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MusicBERT (transformer encoder sobre codificacion Octuple), MuseTok (codificador mas cuantizador), JEPA (codificador de contexto con EMA) |
| Parametros totales | MusicBERT: 97,0 M; MuseTok: 43,7 M (39,5 M de parametros aprendidos, codebook congelado); JEPA: 53,7 M (codificador de contexto) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; JEPA entrenado con secuencia 512 |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el dominio es musical, no linguistico) |
| Licencia | MIT |
| Formato de pesos | `.ckpt` de PyTorch Lightning (los pesos estan bajo la clave `state_dict`); MusicBERT convertido en `.pt` |

## Arquitectura y entrenamiento

MusicBERT es un transformer encoder que opera sobre la codificacion Octuple de partituras, una representacion por compases que factoriza la musica en ocho atributos (tempo, compas, tonalidad, division, posicion, pitch, duracion y tipo de nota). Las tres variantes del repositorio comparten arquitectura y numero de parametros (97,0 M), y solo difieren en la receta de optimizacion. La variante `musicbert_adamw_125k_official` es la que usa el articulo: AdamW con decaimiento de peso desacoplado de 0,01, learning rate maximo de 5e-4, betas (0,9; 0,98), epsilon 1e-6, calentamiento de 25.000 pasos, lote de 4x64 = 256 y precision mixta bf16, durante 125.000 pasos. La variante `musicbert_adamw_80k` es una ejecucion anterior de 80.000 pasos sustituida por la de 125.000, y `musicbert_old_coupledL2_80k` es una version defectuosa que aplica el decaimiento L2 acoplado dentro de Adam, conservada unicamente como comparacion.

MuseTok es un tokenizador musical aprendido compuesto por un codificador y un cuantizador; se reentreno sobre MuseScore filtrado durante 45.000 pasos con Adam, learning rate de 1e-4 a 5e-6 con decaimiento coseno, calentamiento de 200 pasos, lote de 16x4 = 64, fp32 y recorte de gradiente de 0,5. JEPA sigue el estilo de Hachana y Rasheed y se entreno durante 69.585 pasos (cinco epocas) con AdamW, learning rate 1e-4, decaimiento de peso 0,05, betas (0,9; 0,95), calentamiento del 5 %, EMA de 0,996 a 1, lote de 8x8 = 64, secuencia de 512 y bf16. El repositorio incluye ademas los ficheros YAML de configuracion junto a cada checkpoint y el punto de entrada `code/train_musicbert_adamw.py` para las ejecuciones con AdamW.

## Capacidades

- Representacion de partituras musicales en el espacio latente de MusicBERT, util para tareas posteriores de clasificacion, etiquetado y recuperacion.
- Tokenizacion musical discreta mediante MuseTok, que convierte secuencias Octuple en tokens cuantizados.
- Aprendizaje auto-supervisado de representaciones con JEPA, orientado a predecir representaciones en lugar de reconstruir la entrada.
- Extraccion de caracteristicas para tareas MIR (genero, estado de animo, artista, etiquetas) mediante cabezas entrenadas aguas abajo.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision, tool calling, agentes ni multilingue; el repositorio es exclusivamente musical.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Reproduccion de experimentos del articulo BenchMIR: cargar `musicbert_adamw_125k_official` con la configuracion YAML adjunta y reejecutar la evaluacion para verificar las cifras publicadas en la tabla del articulo.
- Auditoria de decisiones de optimizacion: comparar `musicbert_adamw_125k_official` con `musicbert_old_coupledL2_80k` para medir el impacto del decaimiento L2 acoplado frente al desacoplado en tareas MIR aguas abajo.
- Punto de partida para clasificacion de genero musical: congelar el encoder de MusicBERT y entrenar una cabeza lineal sobre representaciones del token de clase, aprovechando los 97,0 M de parametros preentrenados en 890,7 mil secuencias.
- Tokenizacion de corpus musicales: usar MuseTok para convertir partituras en Octuple a secuencias discretas y alimentar modelos generativos o de recuperacion sobre un vocabulario controlado.
- Investigacion en representaciones auto-supervisadas: emplear el checkpoint de JEPA como linea base para comparar objetivos de prediccion latente frente a objetivos de reconstruccion en dominios musicales.
- Etiquetado automatico de archivos MuseScore: procesar lotes de partituras con el encoder de MusicBERT para generar embeddings y agruparlas por similitud estilistica.
- Verificacion de integridad de artefactos: comprobar los hashes SHA-256 publicados antes de usar los pesos en pipelines de evaluacion, dado que el repositorio incluye el valor esperado de cada fichero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente identifica que fila de la tabla del articulo corresponde a cada checkpoint, sin incluir las metricas numericas obtenidas.

## Requisitos de hardware

- VRAM estimada para inferencia: MusicBERT (97,0 M de parametros) ocupa aproximadamente 0,4 GB en fp32 y 0,2 GB en bf16 solo para pesos; los ficheros `.ckpt` de 1,24 GB incluyen estado del optimizador y no reflejan el uso en inferencia.
- MuseTok (43,7 M de parametros) y JEPA (53,7 M de parametros) caben holgadamente en cualquier GPU de consumo con menos de 1 GB de VRAM para los pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; una RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo es tan pequeno que la GPU dedicada aporta poco frente a CPU para inferencia por lotes pequenos.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas, e incluso en CPU para inferencia.
- Opciones de despliegue: los checkpoints son de PyTorch Lightning y requieren cargar `state_dict`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI. El codigo de entrenamiento esta en `code/train_musicbert_adamw.py`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MusicBERT (AdamW, 125k) | 97,0 M | no disponible | Musica (Octuple) | MIT | Hugging Face |
| MusicBERT released converted | 97,0 M | no disponible | Musica (Octuple) | MIT (pesos originales de Microsoft muzic) | Hugging Face |
| MuseTok filtrado | 43,7 M | no disponible | Musica (tokenizacion) | MIT | Hugging Face |
| JEPA filtrado | 53,7 M | 512 (entrenamiento) | Musica (representaciones) | MIT | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada, por lo que la comparativa se limita a parametros, contexto de entrenamiento y licencia.

## Limitaciones y advertencias

- El repositorio no es un modelo listo para inferencia: los `.ckpt` incluyen estado del optimizador y requieren extraer `state_dict` antes de usar los pesos.
- `musicbert_old_coupledL2_80k` se entreno con un optimizador defectuoso (L2 acoplado en Adam) y no debe usarse como linea base valida; el propio autor lo conserva solo para comparacion.
- `musicbert_adamw_80k` quedo sustituido por la ejecucion de 125.000 pasos; usarlo como referencia puede infravalorar el rendimiento del modelo final.
- El checkpoint `musicbert_released_converted` no fue entrenado por los autores y carece de configuracion de entrenamiento asociada en el repositorio.
- El dominio es exclusivamente musical: no hay soporte linguistico, de codigo ni multimodal, y no se documentan sesgos sociales ni de otro tipo.
- No se publican resultados de benchmarks ni evaluaciones de robustez, por lo que el riesgo de alucinacion o degradacion en dominios fuera de distribucion no esta cuantificado.
- La licencia MIT permite uso comercial, pero los pesos convertidos de MusicBERT proceden del repositorio `muzic` de Microsoft y conviene verificar las condiciones originales de ese proyecto antes de redistribuirlos.
- No se documentan tipos de cuantizacion ni formatos GGUF, lo que limita el despliegue en entornos de inferencia optimizados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SoundOfAILabs/benchmir-baseline-checkpoints
- Repositorio original de MusicBERT (Microsoft muzic): https://github.com/microsoft/muzic
- Articulo BenchMIR: no disponible en la informacion proporcionada
- Demo o espacio de inferencia: no disponible
