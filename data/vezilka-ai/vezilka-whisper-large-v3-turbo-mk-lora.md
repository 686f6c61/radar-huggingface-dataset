# vezilka-ai/vezilka-whisper-large-v3-turbo-mk-lora

## Resumen

vezilka-whisper-large-v3-turbo-mk-lora es un adaptador LoRA para reconocimiento automatico del habla (ASR) en macedonio, construido sobre el modelo base Whisper Large V3 Turbo de OpenAI. Lo desarrolla VEZILKA, la antena nacional de la AI Factory de Macedonia del Norte, liderada por la Facultad de Ingenieria Informatica de la Universidad Ss. Cyril and Methodius de Skopje. El adaptador resuelve el problema de la baja cobertura del macedonio en los modelos ASR multilingues genericos, especializando el decodificador y el codificador de Whisper hacia este idioma.

Tecnicamente es un adaptador de 19,7 millones de parametros (almacenados en float32) sobre los 809 millones de parametros del modelo base, con rango 64 y alpha 128, aplicado a las proyecciones query, key y value de cada capa de atencion. El modelo base es un transformer encoder-decoder sobre espectrogramas log-mel con 32 capas de encoder y 4 de decoder. El adaptador se publica por separado: el repositorio no incluye los pesos del modelo base.

Su relevancia actual radica en que es el modelo de voz de Vezilka con mayor precision en el benchmark de clases de FINKI, con un WER del 4,51 % en el conjunto completo y del 4,15 % en la variante equilibrada por hablante. La licencia es no comercial (CC BY-NC 4.0) debido a que parte de los datos de entrenamiento son transcripciones de videos de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 64, alpha 128) sobre Whisper Large V3 Turbo (WhisperForConditionalGeneration), transformer encoder-decoder sobre espectrogramas log-mel, 32 capas de encoder y 4 de decoder |
| Parametros totales | 19,7 millones en el adaptador (float32); 809 millones en el modelo base |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (Whisper procesa ventanas de audio de 30 segundos) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Macedonio (mk) |
| Licencia | CC BY-NC 4.0 (solo uso no comercial) |
| Formato de pesos | safetensors (adaptador PEFT) |
| Modulos adaptados | Query, key y value de todas las capas de atencion: 96 modulos en el encoder y 24 en el decoder (self-attention y cross-attention) |
| Version | 1.0.0 |
| Fecha de publicacion | Octubre de 2026 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre openai/whisper-large-v3-turbo (revision 41f01f3fe87f), un transformer encoder-decoder que consume espectrogramas log-mel. Los pesos del modelo base permanecen congelados y solo se entrena el adaptador LoRA, que ataca las proyecciones query, key y value de las 96 capas de atencion del encoder y las 24 del decoder. La configuracion de entrenamiento lista tambien o_proj, pero Whisper denomina a su proyeccion de salida out_proj, por lo que las proyecciones de salida no se adaptan. Se uso Seq2SeqTrainer de Hugging Face Transformers junto con PEFT, con rango 64, alpha 128 y dropout 0,05.

El entrenamiento fue en dos etapas. La primera entreno un adaptador nuevo sobre 12.595 clips (104,6 horas) de videos online en macedonio. La segunda continuo ese adaptador con 10.102 clips adicionales (79,1 horas) de videos online y 3.157 clips (10 horas) de discurso donado a traves de doniraj.vezilka.ai, mas una muestra de repeticion de 15 horas de la etapa 1. En la etapa 2 se descartaron clips de mas de 30 segundos y se reservo un 10 % de cada fuente para validacion, quedando unos 13.700 clips de entrenamiento. Hiperparametros clave: 5 epocas por etapa, AdamW con beta1 0,9 y beta2 0,999, learning rate pico de 5e-4 con warmup lineal del 5 % y decaimiento coseno, batch efectivo de 16, precision mixta bfloat16, semilla 42 y recorte de gradiente con norma maxima 1,0. El computo total fue de 2,29 x 10^20 FLOPs en una unica GPU NVIDIA A100 de 80 GB.

## Capacidades

- Transcripcion de audio en macedonio a texto, con salida solo de texto.
- Reconocimiento de habla espontanea en grabaciones de clase y videos online, dominio sobre el que se entreno.
- Manejo de clips de hasta 30 segundos por ventana, el limite nativo de Whisper.
- Capacidad multilingue heredada del modelo base, aunque el adaptador esta especializado en macedonio y no se ha evaluado en otros idiomas.
- No soporta tool calling ni function calling.
- No implementa razonamiento multi-paso ni modo de pensamiento.
- No procesa vision ni audio mas alla del pipeline ASR estandar.
- No se documenta soporte de marcas de tiempo ni de diarizacion de hablantes.

## Casos de uso

- Transcripcion de clases universitarias: el adaptador se entreno parcialmente con el dominio de clases de FINKI y obtiene un WER del 4,51 % en ese benchmark, por lo que es adecuado para generar apuntes y subtitulos de grabaciones docentes en macedonio.
- Subtitulado de videos online en macedonio: el modelo se entreno con 183,7 horas de videos online con transcripciones, lo que lo hace apropiado para pipelines de generacion de subtitulos en plataformas de contenido macedonio.
- Archivado y busqueda de contenido audiovisual: transcribir un corpus de video para indexacion textual y busqueda semantica posterior, usando el adaptador sobre Whisper Large V3 Turbo con ventanas de 30 segundos.
- Investigacion linguistica en macedonio: generar transcripciones a escala de corpus orales para analisis fonetico, lexico o sintactico, con la advertencia de que los datos de entrenamiento no estan liberados publicamente.
- Prototipos de asistentes de voz en macedonio: integrar el adaptador en un pipeline ASR previo a un modulo de comprension o traduccion, siempre en contextos no comerciales por la licencia.
- Evaluacion comparativa de ASR para lenguas de bajos recursos: servir como referencia reproducible sobre el benchmark FINKI para comparar futuros adaptadores del mismo idioma.
- Accesibilidad: transcripcion de material audiovisual para personas con discapacidad auditiva en entornos educativos o divulgativos macedonios, enmarcado en uso no comercial.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| Vezilka FINKI Lecture ASR Benchmark (full) | WER | 4,51 % |
| Vezilka FINKI Lecture ASR Benchmark (full) | CER | 1,52 % |
| Vezilka FINKI Lecture ASR Benchmark (speaker-balanced) | WER | 4,15 % |
| Vezilka FINKI Lecture ASR Benchmark (speaker-balanced) | CER | 1,36 % |

Las grabaciones del benchmark FINKI no forman parte de los datos de entrenamiento. No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- El adaptador ocupa unos 0,1 GB en el repositorio, pero requiere cargar el modelo base Whisper Large V3 Turbo de 809 millones de parametros.
- VRAM estimada para inferencia en float16: en torno a 2 GB para los pesos del modelo base, mas overhead de activaciones y audio; en la practica, 4-6 GB de VRAM son suficientes para inferencia por lotes pequenos.
- GPU recomendadas: NVIDIA A100 80 GB para entrenamiento (unica GPU usada por el autor); para inferencia, cualquier GPU con al menos 6 GB de VRAM, como RTX 3060, RTX 4060, RTX 4090, A10 o L4.
- Cabe en GPU de consumo: si, en modelos con 6 GB o mas de VRAM, incluyendo RTX 3060 y superiores.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador sobre el modelo base; llama.cpp y Ollama no soportan adaptadores PEFT de Whisper de forma directa; vLLM y TGI tienen soporte limitado de adaptadores LoRA para Whisper, por lo que la ruta mas segura es transformers con PEFT.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vezilka-whisper-large-v3-turbo-mk-lora | 19,7 M adaptador + 809 M base | 30 s por ventana | Macedonio | CC BY-NC 4.0 | Hugging Face (adaptador) |
| openai/whisper-large-v3-turbo | 809 M | 30 s por ventana | Multilingue (99 idiomas) | MIT | Hugging Face |
| openai/whisper-large-v3 | 1.550 M | 30 s por ventana | Multilingue (99 idiomas) | MIT | Hugging Face |

Frente a Whisper Large V3 Turbo sin adaptar, este modelo anade especializacion en macedonio y un WER declarado del 4,51 % en el benchmark FINKI, a costa de una licencia no comercial. Frente a Whisper Large V3, el modelo base Turbo es mas pequeno y rapido, y el adaptador mantiene ese tamano. No se dispone de resultados de benchmarks de los modelos base en el mismo conjunto FINKI para una comparacion directa.

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: prohibido el uso comercial. La restriccion deriva de que los datos de entrenamiento incluyen transcripciones de videos de terceros no liberados publicamente.
- El repositorio no incluye los pesos del modelo base: es necesario descargar openai/whisper-large-v3-turbo por separado.
- El modelo esta especializado unicamente en macedonio; su rendimiento en otros idiomas no se ha evaluado y probablemente degrade la calidad del modelo base.
- Ventana de audio de 30 segundos por segmento, limitacion heredada de Whisper; audios mas largos requieren segmentacion manual.
- Riesgo de alucinacion en pasajes de audio con ruido, silencios largos o habla solapada, comportamiento tipico de la familia Whisper.
- Sesgos potenciales derivados de la composicion del corpus: videos online y donaciones voluntarias, sin control documentado de equilibrio demografico, acento o genero.
- Los datos contienen datos personales en forma de voz (la voz puede identificar a la persona), aunque no se usaron nombres, identificadores ni atributos demograficos en el entrenamiento y la salida es solo texto.
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente (verified: false).
- No se documentan tasas de error por tipo de habla (conversacional, telefonica, con acento no estandar) fuera del dominio de clases.
- La fecha de creacion del repositorio (octubre de 2026) y la licencia no comercial limitan su adopcion en productos comerciales sin una licencia alternativa del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vezilka-ai/vezilka-whisper-large-v3-turbo-mk-lora
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Dataset de voz macedonia: https://huggingface.co/datasets/vezilka-ai/macedonian-speech
- Plataforma de donacion de voz: https://doniraj.vezilka.ai
- Licencia CC BY-NC 4.0: https://creativecommons.org/licenses/by-nc/4.0/
- Licencia CC BY 4.0 (datos donados): https://creativecommons.org/licenses/by/4.0/
- Contacto del autor: contact@vezilka.ai
