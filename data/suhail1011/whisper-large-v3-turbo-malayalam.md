# Suhail1011/whisper-large-v3-turbo-malayalam

## Resumen

whisper-large-v3-turbo-malayalam es un ajuste fino mediante LoRA del modelo openai/whisper-large-v3-turbo para reconocimiento automatico del habla (ASR) en malayalam. Lo desarrolla el usuario Suhail1011 y su objetivo es resolver un problema concreto y bien documentado: el modelo base de Whisper, incluso forzando el idioma a malayalam, tiende a transcribir el habla malayalam en escritura devanagari de forma fonetica, lo que dispara las tasas de error por encima del 100 % de WER. Este ajuste corrige ese comportamiento y lleva el WER a valores utilizables.

El modelo mantiene la arquitectura encoder-decoder transformer de Whisper, con el encoder congelado durante el entrenamiento y adaptadores LoRA aplicados unicamente a las proyecciones de atencion y MLP del decoder. Los adaptadores se fusionan en los pesos base, de modo que el checkpoint se carga como cualquier modelo Whisper estandar con la libreria transformers.

Es relevante porque demuestra que con un presupuesto minimo (una sola GPU T4 de Colab gratuita) y unas 50 horas de audio se puede adaptar un modelo multilingue grande a un idioma de bajos recursos con una mejora dramatica: el WER normalizado pasa de 130,93 a 44,87 en IMaSC y de 112,16 a 63,17 en FLEURS. Aun asi, los errores absolutos siguen siendo altos para produccion, especialmente en audio fuera de dominio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo), encoder congelado, LoRA en decoder fusionado |
| Parametros totales | 808.878.080 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de audio de 30 s por segmento (herencia de Whisper) |
| Tipos de cuantizacion | no disponible (el autor no documenta cuantizaciones; al ser Whisper es convertible a GGUF/fp16, pero no se declara) |
| Idiomas soportados | malayalam (ml) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de openai/whisper-large-v3-turbo, un transformer encoder-decoder con atencion estandar (no hay atencion lineal ni mecanismos hibridos SSM). El ajuste se realizo con LoRA de rango r=32 y alpha=64 aplicado exclusivamente a las proyecciones de atencion y MLP del decoder, manteniendo el encoder de audio completamente congelado. El entrenamiento uso precision mixta fp16 y se ejecuto en una unica GPU T4 de la capa gratuita de Google Colab. Tras el entrenamiento, los adaptadores se fusionaron en los pesos base, por lo que el resultado es un checkpoint Whisper convencional sin dependencia de PEFT en inferencia.

Los datos de entrenamiento provienen del corpus IMaSC (CC-BY-SA-4.0, aproximadamente 50 horas de audio, 8 hablantes) con una particion train/validation/test disjunta por hablante, de modo que los hablantes de test nunca se vieron durante el entrenamiento. No se documenta el uso de RLHF ni DPO, algo esperable en un modelo ASR. La innovacion principal no es arquitectonica sino metodologica: el autor identifica que el normalizador BasicTextNormalizer de Whisper destruye las marcas combinantes del malayalam (signos vocales, virama, anusvara) y propone una normalizacion especifica del malayalam (NFC, unificacion de chillus, eliminacion de ZWJ/ZWNJ y puntuacion) para medir el WER de forma justa. El codigo de entrenamiento, evaluacion y el notebook de reproduccion estan publicados en el repositorio de GitHub del autor.

## Capacidades

- Reconocimiento automatico del habla en malayalam con salida en escritura malayalam nativa, corrigiendo la tendencia del modelo base a escribir en devanagari.
- Transcripcion de audio de hasta 30 segundos por segmento; clips mas largos se procesan por trozos de 30 s (el autor transcribio asi 14 clips de FLEURS).
- Decodificacion greedy en fp16 con soporte de `language="malayalam"` y `task="transcribe"` mediante el pipeline de transformers.
- Integracion directa con el ecosistema transformers (`pipeline("automatic-speech-recognition")`), compatible con endpoints.
- No soporta tool calling ni function calling (es un modelo ASR, no un LLM conversacional).
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada: solo malayalam; no se documenta retencion de otros idiomas de Whisper.
- No dispone de modo thinking, vision ni audio generativo.

## Casos de uso

- Transcripcion de noticias y locucion leida: el modelo rinde mejor en habla leida, que es precisamente el dominio de IMaSC; resulta adecuado para digitalizar archivos de radio o television en malayalam con revision humana posterior.
- Subtitulado automatico de contenido audiovisual en malayalam: la ventana de 30 s por segmento encaja con la segmentacion habitual de subtitulos, y el CER del 7,98 % en IMaSC sugiere que la estructura de caracteres se conserva razonablemente aunque el WER sea alto.
- Generacion de borradores de transcripcion para periodistas y documentalistas: dado el WER del 44,87 % en dominio leido, el modelo sirve como primera pasada que acelera la transcripcion manual, no como sustituto del revisor.
- Investigacion en ASR de bajos recursos: el modelo y su codigo de evaluacion con normalizacion especifica del malayalam sirven de referencia reproducible para comparar futuros ajustes sobre Whisper.
- Experimentacion academica con LoRA en ASR: el hecho de que se entrene en una T4 gratuita lo hace util como caso de estudio de adaptacion eficiente de modelos grandes a idiomas con pocos recursos.
- Procesamiento por lotes de corpus de audio malayalam: con 808 millones de parametros y fp16, se puede desplegar en GPUs modestas para transcribir grandes volumenes con posterior correccion automatica o humana.
- No es adecuado para atencion al cliente en tiempo real ni para audio conversacional ruidoso o code-mixed (Manglish), segun advierte el propio autor.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados), con WER y CER en porcentaje y normalizacion especifica del malayalam (ml-norm):

| Test set | Modelo | WER (ml-norm) | CER (ml-norm) | WER (raw) | WER (norm. basica Whisper) |
|---|---|---|---|---|---|
| IMaSC, hablantes no vistos (n=3242) | whisper-large-v3-turbo zero-shot | 130,93 | 102,50 | 129,97 | 100,93 |
| IMaSC, hablantes no vistos (n=3242) | este modelo | 44,87 | 7,98 | 45,86 | 14,06 |
| FLEURS ml_in test (n=958) | whisper-large-v3-turbo zero-shot | 112,16 | 97,44 | 112,99 | 100,22 |
| FLEURS ml_in test (n=958) | este modelo | 63,17 | 20,33 | 64,50 | 28,79 |

El autor incluye intervalos de confianza bootstrap del 95 % sobre las emisiones. El WER zero-shot supera el 100 % porque el modelo base escribe el malayalam en devanagari fonetico y a veces se repite, generando mas errores que palabras de referencia. La configuracion de evaluacion fue decodificacion greedy, fp16, batch de 8 y troceado de clips mayores de 30 s.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,6 GB en fp16 (el repo pesa 1,6 GB), con margen adicional para activaciones y audio; en la practica cabe comodamente en 4-6 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el propio autor entreno en una T4 (16 GB). Funciona en A100, H100, RTX 4090 y gamas inferiores.
- Cabe en GPU de consumo: si, en RTX 3060, RTX 4060, RTX 4090 y similares; tambien en GPUs integradas o CPU con cuantizacion, aunque el autor no documenta conversiones.
- Opciones de despliegue: transformers (pipeline oficial), servidores compatibles con endpoints de Hugging Face; al ser un checkpoint Whisper estandar es convertible a otros runtimes, pero el autor solo documenta transformers.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Suhail1011/whisper-large-v3-turbo-malayalam | 808,9 M | 30 s/segmento | LoRA sobre Whisper large-v3-turbo | apache-2.0 | Hugging Face, 42 descargas |
| thennal/whisper-medium-ml | no disponible en la informacion | 30 s/segmento (Whisper medium) | Ajuste de Whisper medium para malayalam | no disponible | Hugging Face |
| smcproject/Malwhisper-v1-medium | no disponible en la informacion | 30 s/segmento (Whisper medium) | Ajuste de Whisper medium para malayalam | no disponible | Hugging Face |
| openai/whisper-large-v3-turbo | 808,9 M | 30 s/segmento | Modelo base multilingue | MIT (modelo original) | Hugging Face |

No se dispone de resultados de benchmarks de los modelos alternativos en la informacion proporcionada, por lo que no es posible comparar WER de forma directa. El propio autor cita thennal/whisper-medium-ml y smcproject/Malwhisper-v1-medium como trabajos previos de Whisper en malayalam.

## Limitaciones y advertencias

- IMaSC es habla leida de un numero reducido de hablantes (8); cabe esperar un error notablemente mayor en audio conversacional, ruidoso o code-mixed (Manglish).
- Los numeros, prestamos del ingles y nombres propios son fuentes frecuentes de error segun el autor.
- El WER absoluto sigue siendo alto (44,87 en IMaSC y 63,17 en FLEURS), por lo que no es apto para transcripcion sin supervision en produccion.
- Riesgo de alucinacion y repeticiones heredado del modelo base, especialmente fuera de dominio; el autor documenta repeticiones en el modelo base zero-shot.
- Sesgos desconocidos: no se documenta analisis de sesgo por genero, edad o dialecto; la muestra de hablantes es muy pequena.
- Solo soporta malayalam; no se garantiza el comportamiento en otros idiomas de Whisper tras el ajuste.
- Licencia apache-2.0, que permite uso comercial, pero los datos de entrenamiento IMaSC son CC-BY-SA-4.0, lo que conviene revisar si se redistribuye el modelo en contextos con requisitos de atribucion.
- Los resultados de benchmarks estan marcados como no verificados (`verified: false`) y proceden del propio autor.
- El modelo tiene un uso muy bajo (42 descargas, 0 likes) y no hay validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suhail1011/whisper-large-v3-turbo-malayalam
- Codigo de entrenamiento y evaluacion: https://github.com/suhail1011/whisper-malayalam
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Dataset IMaSC: https://huggingface.co/datasets/thennal/IMaSC
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Trabajo previo en malayalam: https://huggingface.co/thennal/whisper-medium-ml
- Trabajo previo en malayalam: https://huggingface.co/smcproject/Malwhisper-v1-medium
