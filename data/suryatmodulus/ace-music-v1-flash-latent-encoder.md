# suryatmodulus/ACE-Music-v1-Flash-Latent-Encoder

## Resumen

ACE Music v1 Flash Latent Encoder es un modelo comunitario de extracción de características de audio cuyo objetivo es convertir una canción real en el espacio latente que utiliza ACE Music v1 Flash, un modelo generativo de música basado en un transformer de difusión (DiT). El problema que resuelve es concreto: el modelo Flash se publicó con un decodificador pero sin codificador, de modo que no existía una vía oficial para introducir audio real en su espacio latente. Este proyecto propone una solución de compromiso: pasar la canción por el VAE de YuE2 y traducir después ese latente al espacio de Flash mediante una red convolucional de 43 millones de parámetros.

El modelo lo desarrolla el usuario independiente suryatmodulus y no está afiliado ni respaldado por ACE Music. Se distribuye como derivado de ACE Music v1 Flash bajo la licencia comunitaria de dicho modelo, restringida a investigación, aprendizaje y proyectos personales, sin uso comercial. El repositorio ocupa 0,2 GB e incluye el traductor en safetensors (171 MB), un script de codificación y el registro de entrenamiento.

Se trata de un experimento temprano, no de un codificador de calidad de producción. El propio autor advierte que la decodificación suena algo apagada y que las grabaciones reales quedan más lejos de la distribución de entrenamiento que las canciones sintéticas usadas para entrenar. Su interés es principalmente práctico para quien quiera experimentar con continuación de audio dentro del ecosistema Flash.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red convolucional traductora de latentes (43M parámetros) sobre el VAE de YuE2; el modelo destino es un DiT (ACE Music v1 Flash) |
| Parámetros totales | 43 millones (traductor) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; procesa audio en fragmentos de 40 segundos con solapamiento |
| Tipos de cuantización | no disponible; pesos en float32 según el formato de salida del latente |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | ace-music-v1-flash-community-license (solo investigación, aprendizaje y proyectos personales; sin uso comercial); la dependencia YuE2 VAE es CC BY-NC 4.0 |
| Formato de pesos | safetensors (flash-latent-translator-v1.safetensors, 171 MB) |

## Arquitectura y entrenamiento

El sistema completo tiene tres etapas. Primero, la canción pasa por el codificador del VAE de YuE2, que produce 64 canales a 25 fotogramas por segundo sobre audio de 48 kHz. Después, una red convolucional de 43 millones de parámetros traduce ese latente a 128 canales manteniendo la misma tasa de 25 fotogramas por segundo, de modo que los fotogramas se alinean uno a uno sin reescalado temporal. Finalmente, el decodificador propio de Flash reconstruye audio desde ese latente, o bien el DiT de Flash puede operar directamente sobre él. El resultado se guarda como un array float32 de forma `[frames, 128]`.

El entrenamiento se realizó sobre 195 canciones (8,4 horas) generadas íntegramente por Flash en el servidor del autor. Para cada canción se volvió a renderizar con el latente del DiT guardado y se codificó ese render con el VAE de YuE2, obteniendo el mismo audio en ambos espacios. El traductor aprendió la correspondencia con una pérdida L1 más L2 sobre los latentes, durante 6000 pasos, en aproximadamente siete minutos y medio sobre una H100. Se reservaron 8 canciones de Flash para validación. El autor probó además a entrenar a través del decodificador de Flash, tanto en el espectro (resultado granulado) como en la forma de onda (resultado apagado), y descartó ambas variantes en favor de la versión simple.

## Capacidades

- Extracción de características: convierte audio musical en latentes de 128 canales a 25 fotogramas por segundo, compatibles con el decodificador y el DiT de ACE Music v1 Flash.
- Codificación por fragmentos: procesa canciones largas en trozos de 40 segundos con solapamiento.
- Decodificación de verificación: el script permite reconstruir el audio desde el latente usando el decodificador oficial de Flash para comprobar el resultado.
- Continuación de canciones: al disponer del latente de una canción real, el DiT de Flash puede continuarla conservando su timbre y características en la parte nueva.
- Integración con el tokenizador de audio de Flash: el autor combinó los tokens de la canción (obtenidos con el tokenizador oficial) con este latente para indicar la parte ya escrita.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes; es exclusivamente un componente de audio.
- Sin capacidades multilingües en el sentido textual; no se documenta cobertura de idiomas.

## Casos de uso

- Continuación de canciones existentes: dado el latente de una canción real, alimentar el DiT de Flash para generar una prolongación que mantenga el carácter sonoro de la pieza original, algo imposible sin un codificador.
- Experimentación en investigación sobre espacios latentes de audio: comparar cómo se comporta un latente traducido frente al latente nativo de Flash en tareas de reconstrucción y generación.
- Creación de variaciones estilísticas: usar el latente como condición de partida para que el DiT genere nuevas secciones con coherencia tímbrica respecto al material original.
- Evaluación de decodificadores: reconstruir audio desde latentes traducidos para medir la fidelidad del decodificador de Flash con material ajeno a su distribución de entrenamiento.
- Docencia y aprendizaje: estudiar de forma práctica la correspondencia entre dos espacios latentes de audio (YuE2 y Flash) con un modelo pequeño y un script reproducible.
- Prototipado de herramientas de edición musical: integrar la codificación en un pipeline que permita editar o extender fragmentos de una canción dentro del ecosistema Flash.
- Análisis comparativo de VAEs de audio: usar el traductor como puente para contrastar representaciones de 64 y 128 canales sobre el mismo audio.

## Benchmarks y rendimiento

El autor publica métricas sobre 8 canciones de Flash reservadas para validación:

| Métrica | Resultado |
|---|---|
| Coeficiente de determinación (R²) sobre la variación del latente real | 0,62 |
| Diferencia media log-mel entre la decodificación del latente traducido y la del latente real | 3,1 dB |
| Dispersión de los latentes traducidos frente a los reales | 97% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, algo esperable al tratarse de un modelo de audio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 43 millones de parámetros en float32 el traductor ocupa unos 172 MB, pero hay que sumar el VAE de YuE2 y, si se decodifica, el decodificador de Flash.
- GPU recomendadas: el entrenamiento se hizo en una H100; para inferencia basta con una GPU consumer moderna, aunque no se documentan requisitos mínimos.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con suficiente memoria para el VAE de YuE2 y el decodificador de Flash; no se especifica el mínimo.
- Opciones de despliegue: script propio `flash_encode.py` con PyTorch, transformers 4.57.6, safetensors, soundfile, soxr y numpy; requiere el código y los pesos de ACE Music v1 Flash para decodificar.
- Latencia y throughput: no disponibles; el entrenamiento de 6000 pasos tardó unos 7,5 minutos en una H100, dato no extrapolable a inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ACE Music v1 Flash Latent Encoder | Traductor de latentes (convolucional) | 43M | fragmentos de 40 s | Comunitaria, solo investigación y uso personal | Hugging Face |
| YuE2 VAE | VAE de audio (codificador/decodificador) | no disponible | no disponible | CC BY-NC 4.0 | Hugging Face (m-a-p/YuE2-Vae) |
| ACE Music v1 Flash | DiT generativo de música | no disponible | no disponible | Comunitaria | Hugging Face y GitHub |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada, por lo que la comparación se limita a tipo, licencia y disponibilidad.

## Limitaciones y advertencias

- Calidad limitada: el autor califica el resultado como no de alta calidad; la decodificación suena algo apagada y se pierde detalle fino.
- No es un codificador nativo de Flash: es una traducción aprendida a partir de canciones generadas por Flash, por lo que las grabaciones reales quedan más lejos de la distribución de entrenamiento.
- Niveles de audio: el modelo aprendió con los niveles bajos propios de Flash; los masters con volumen alto pueden volver unos dB más bajos y con clipping. Se recomienda usar `--gain-db -6`.
- Orden de los datos: guardar los latentes en orden de filas; un array transpuesto se lee desordenado en las herramientas de Flash y decodifica como ruido.
- Dependencia externa: requiere el VAE de YuE2, con licencia CC BY-NC 4.0, que se descarga la primera vez.
- Restricciones de licencia: uso permitido solo para investigación, aprendizaje y proyectos personales; el uso comercial está prohibido tanto por la licencia comunitaria de Flash como por la CC BY-NC 4.0 de YuE2.
- Integración incompleta: el código oficial de Flash aún no permite pasarle un latente directamente; el autor lo hizo en su propia versión del motor.
- Riesgo de alucinación: no aplica en el sentido textual, pero la reconstrucción puede introducir artefactos y diferencias audibles respecto al original.
- Sesgos: al entrenarse solo con música generada por Flash, el modelo puede estar sesgado hacia las características estilísticas y de mezcla de ese generador.
- Idiomas: no se documenta cobertura lingüística ni de géneros musicales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/suryatmodulus/ACE-Music-v1-Flash-Latent-Encoder
- ACE Music v1 Flash (modelo base): https://huggingface.co/ACE-Music/ACE-Music-V1-Flash
- Código de ACE Music v1 Flash: https://github.com/ACE-Music/ACE-Music-V1-Flash
- VAE de YuE2: https://huggingface.co/m-a-p/YuE2-Vae
- Tokenizador de audio de Flash: https://huggingface.co/HoppouAI/ACE-Music-v1-Flash-Audio-Tokenizer
- Sitio de ACE Music: https://acemusic.ai
- Licencia del modelo (archivo LICENSE en el repositorio)
