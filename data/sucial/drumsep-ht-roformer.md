# Sucial/drumsep-ht-roformer

## Resumen

drumsep_ht_roformer es un modelo de separacion de fuentes de audio orientado exclusivamente a bateria, desarrollado por el usuario Sucial y publicado en Hugging Face. Se trata de un HTRoFormer (Hybrid Transformer RoFormer), una arquitectura que combina ramas de atencion en el dominio temporal y en el dominio tiempo-frecuencia para separar una mezcla de bateria en seis stems: bombo (kick), caja (snare), charles (hihat), tom, platillo (cymbal) y "other".

El modelo resuelve un problema concreto de produccion musical y procesado de audio: aislar los componentes individuales de una pista de bateria para tareas de mezcla, remezcla, transcripcion o edicion. Su relevancia practica radica en que ofrece una separacion de seis stems con un pipeline de inferencia muy ligero en dependencias (solo PyTorch para el modelo, mas soundfile/librosa para E/S de audio) y un unico checkpoint de 0,7 GB.

El autor advierte explicitamente en la model card que el modelo tiene problemas legales y esta estrictamente prohibido su uso comercial. No se proporcionan datos sobre el dataset de entrenamiento, el numero de parametros ni los resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HTRoFormer (Hybrid Transformer RoFormer) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de audio); ventana de chunk por defecto de 266240 muestras (multiplo de 1024) |
| Tipos de cuantizacion | no disponible (checkpoint en precision original, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | no disponible; la model card prohibe estrictamente el uso comercial por "problemas legales" |
| Formato de pesos | checkpoint PyTorch (.ckpt), carga con `strict=True` |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura HTRoFormer, que combina procesamiento en el dominio temporal con procesamiento en el dominio tiempo-frecuencia (STFT) mediante mecanismos de atencion tipo RoFormer. La inferencia usa `F.scaled_dot_product_attention` de PyTorch, sin dependencias adicionales de einops, beartype ni rotary_embedding_torch. El modelo opera sobre espectros complejos: las salidas `stft_real`/`stft_imag` son espectros complejos multiplicados por mascara, no mascaras puras, y la reconstruccion iSTFT requiere hop 1024, `center=True` y ventana Hann.

El procesamiento se realiza por chunks de 266240 muestras (la ventana de entrenamiento), con solapamiento estilo MSST de factor 2 (paso = chunk/2 y fundido lineal de chunk/10 muestras). El modelo estandariza internamente el chunk completo, por lo que `inference.normalize` debe permanecer en `false`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o ajuste fino supervisado.

## Capacidades

- Separacion de audio de bateria en seis stems: kick, snare, hihat, tom, cymbal y other.
- Procesamiento de audio por chunks con solapamiento configurable (`--chunk_size` y `--overlap`).
- Escritura de ficheros de salida en FLAC, con nombres numericos (`1.flac` a `6.flac`) o con nombres de stem (`01_kick.flac`, etc.) mediante `--stem_names`.
- Re-muestreo automatico cuando es necesario (requiere librosa).
- Entrada restringida a audio de bateria ("Drums only").
- No soporta generacion de texto, codigo, vision, tool calling ni razonamiento multi-paso, al ser un modelo puramente de separacion de fuentes.

## Casos de uso

- Remezcla y masterizacion de pistas de bateria: el modelo permite aislar bombo, caja, charles, tom y platillo para ajustar niveles, EQ o compresion de forma independiente en un proyecto de produccion musical.
- Edicion y sustitucion de piezas: al separar los stems, un productor puede reemplazar solo la caja o el bombo por muestras de otra libreria sin alterar el resto de la interpretacion.
- Transcripcion de bateria asistida: los stems aislados facilitan el analisis de patrones ritmicos y la deteccion de golpes por instrumento en tareas de notacion o analisis musical.
- Limpieza de grabaciones en directo: en mezclas de conciertos con microfonos ambientales, la separacion permite recuperar componentes de bateria que de otro modo quedarian enmascarados.
- Creacion de datasets de bateria etiquetados: los seis stems generados sirven como material de entrenamiento o evaluacion para otros modelos de separacion o de transcripcion ritmica.
- Procesado por lotes en pipelines de audio: la inferencia solo requiere PyTorch y soundfile, lo que permite integrar el modelo en scripts de procesado masivo de ficheros WAV/FLAC sin un stack pesado de dependencias.
- Investigacion en separacion de fuentes: el checkpoint y el codigo de inferencia permiten reproducir la separacion con parametros de chunk y solapamiento ajustables para experimentos comparativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint ocupa 0,7 GB, por lo que la inferencia en precision completa cabe con holgura en GPUs consumer de 8 GB o superiores.
- GPU recomendadas: no se especifican; por tamano del checkpoint, cualquier GPU con al menos 4-8 GB de VRAM deberia ser suficiente, incluidas RTX 3060, RTX 4070 o RTX 4090.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU consumer moderna con 8 GB o mas de VRAM.
- Opciones de despliegue: el autor proporciona un script `inference.py` basado en PyTorch; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de audio).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Stems | Parametros | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drumsep_ht_roformer | HTRoFormer (audio) | 6 (kick, snare, hihat, tom, cymbal, other) | no disponible | no disponible; uso comercial prohibido | Hugging Face (Sucial) |
| Demucs (htdemucs) | Hybrid Transformer (audio) | 4 (drums, bass, vocals, other) | no disponible en la informacion | MIT (segun conocimiento general, no verificado aqui) | ampliamente disponible |
| Spleeter | U-Net (audio) | 2 o 4 stems | no disponible en la informacion | MIT (segun conocimiento general, no verificado aqui) | ampliamente disponible |

La comparativa se limita a modelos de separacion de fuentes ampliamente conocidos; no se dispone de datos verificados de parametros ni de benchmarks para establecer una comparacion numerica rigurosa.

## Limitaciones y advertencias

- La model card advierte que el modelo tiene "problemas legales" y prohibe estrictamente su uso comercial; no se detalla la naturaleza de dichos problemas.
- Entrada restringida a audio de bateria ("Drums only"); no esta disenado para separar mezclas musicales completas.
- La longitud del chunk debe ser multiplo de 1024 (por defecto 266240 muestras); de lo contrario, las longitudes de la rama temporal y el numero de tramas STFT no coinciden. El script de inferencia redondea hacia arriba y avisa.
- El modelo estandariza el chunk completo, por lo que pueden aparecer diferencias ligeras en los limites entre chunks; se recomienda el solapamiento estilo MSST de factor 2.
- `inference.normalize` debe permanecer en `false`, ya que el modelo normaliza internamente.
- Las salidas `stft_real`/`stft_imag` son espectros complejos multiplicados por mascara, no mascaras puras; una iSTFT propia debe usar hop 1024, `center=True` y ventana Hann.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion (no aplica a un modelo de separacion) ni evaluacion cuantitativa de calidad de separacion.
- La licencia no esta declarada en los metadatos de Hugging Face, lo que anade incertidumbre juridica adicional al aviso del autor.

## Enlaces

- Hugging Face: https://huggingface.co/Sucial/drumsep-ht-roformer
