# Suarify/kuih-tts-yeeling-cantonese-9mb-v0.1

## Resumen

kuih-tts-yeeling-cantonese-9mb-v0.1 es un modelo de sintesis de voz (text-to-speech) en cantonés desarrollado por Suarify. Se trata de un modelo compacto de 9,27 MB en formato ONNX con cuantizacion int8, disenado para generar audio de 24 kHz mono a partir de texto en hanzi (tradicional o simplificado) exclusivamente en cantonés. La voz corresponde a "Yeeling", una voz femenina, con controles de velocidad, tono y rango tonal.

El modelo se construyo mediante destilacion: un modelo profesor (OmniVoice base, idioma yue) clono la voz de referencia sobre 2.000 frases cotidianas en cantonés, se filtraron mediante reconocimiento de voz (SenseVoice) y se fino-ajustaron las etapas de texto y sonido sobre los clips resultantes. Su principal relevancia es su tamano extremadamente reducido (9 MB), lo que permite despliegues en entornos con recursos muy limitados, aunque con capacidades restringidas a un solo idioma y una sola voz.

La release es muy reciente (creada el 23 de diciembre de 2026) y presenta muy poca actividad: 0 descargas y 0 likes, ademas de no haber pasado aun una revision auditiva por parte del propietario ni disponer de resultados de benchmark publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para TTS en dos etapas (etapa de texto + etapa de sonido), exportada a ONNX |
| Parametros totales | No disponible (tamano de fichero 9,27 MB en int8) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 (ONNX) |
| Idiomas soportados | Cantonés (yue) unicamente |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (int8) |

Entradas del modelo segun la model card:

| Entrada | Tipo | Significado |
|---|---|---|
| `input_ids` | int64 [1,T] | IDs del vocabulario Kokoro v1.1 generados por `frontend/cantonese_layer.py` |
| `speed` | float32 [1] | 1 normal, mayor que 1 mas rapido |
| `pitch` | float32 [1] | Semitonos arriba/abajo; por defecto 0 |
| `range` | float32 [1] | Movimiento tonal: 1 normal, 0,5 mas plano, 1,5 mas animado |

## Arquitectura y entrenamiento

El modelo sigue un enfoque de TTS en dos etapas (etapa de texto y etapa de sonido) sobre la base de la familia Yeeling, con un vocabulario heredado de Kokoro v1.1. El front-end de cantonés (`frontend/cantonese_layer.py`) convierte hanzi a Jyutping mediante ToJyutping tras aplicar OpenCC s2hk, y a continuacion a IPA en el vocabulario del modelo. Los tonos se situan detras de cada silaba: los tonos 1, 2 y 4 reutilizan las marcas tonales del mandarin con forma de tono similar (55, 25, 21), mientras que los tonos 3, 5 y 6 emplean tres marcas nuevas (₃, ₅, ₆), con IDs 26-28.

El proceso de entrenamiento consistio en tres pasos: (1) un modelo profesor OmniVoice (`k2-fsa/OmniVoice`, idioma `yue`) clono la voz de referencia de Yeeling sobre 2.000 frases cotidianas en cantonés del corpus `leeduckgo/cantonese-life-scenarios-corpus` (CC-BY-4.0); (2) se validaron con SenseVoiceSmall (`iic/SenseVoiceSmall`, idioma yue) y se retuvieron 1.741 clips con error de caracteres menor o igual a 0,35 (mediana 0,15); (3) las etapas de texto y sonido de Yeeling se fino-ajustaron sobre esos clips (etapa de sonido durante 60 minutos, con `held_spec_loss` de 4,08 a 2,49). No se menciona el uso de RLHF ni DPO.

## Capacidades

- Sintesis de voz en cantonés a partir de hanzi en escritura tradicional o simplificada.
- Generacion de audio a 24 kHz mono.
- Control de velocidad (`speed`), tono (`pitch` en semitonos) y rango tonal (`range`).
- Controles tonales especificos para los tonos 3, 5 y 6 mediante marcas dedicadas en el vocabulario.
- Voz femenina unica ("Yeeling"); no hay soporte de clonacion de voz ni de seleccion entre voces.
- No habla ingles, malayo, mandarin ni hokkien; para esos idiomas el autor remite a otros modelos (Yeeling rojak o Yeelian).
- Sin soporte de tool calling, function calling ni razonamiento multi-paso (no aplica a un modelo TTS).
- Incluye 10 muestras de audio de ejemplo publicadas en la model card.

## Casos de uso

- Audio-guia o locucion para aplicaciones en cantonés: el modelo puede generar frases de avisos y menus con voz femenina coherente a partir de hanzi, con una huella de solo 9 MB que permite incluirlo en aplicaciones de escritorio o movil.
- Accesibilidad en productos para usuarios de Hong Kong y Guangdong: lectura en voz alta de notificaciones, mensajes o articulos en cantonés tradicional o simplificado.
- Anuncios de transporte publico y sistemas de megafonia embebidos: al ser un modelo ONNX int8 de 9 MB, puede ejecutarse en dispositivos con recursos muy limitados sin GPU dedicada.
- Prototipado rapido de asistentes conversacionales en cantonés: integrable con `onnxruntime` para probar interacciones basicas antes de pasar a un modelo mayor.
- Personalizacion prosodica de locuciones: los parametros `speed`, `pitch` y `range` permiten ajustar el ritmo y la entonacion para distintos estilos (mas plano o mas animado).
- Educacion linguistica o demostraciones de sintesis tonal en cantonés: util para mostrar diferencias tonales mediante el ajuste de pitch y tono en el front-end.
- Generacion de contenidos de divulgacion o redes sociales en cantonés: produccion rapida de clip de audio corto sin infraestructura de TTS en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que se esta ejecutando un benchmark de error de caracteres con SenseVoice sobre 125 frases retenidas y que los resultados se anadiran, pero no se han publicado.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB (modelo int8 de 9,27 MB; la mayor parte del consumo corresponde a las librerias y buffers de `onnxruntime`).
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. En GPU consumer (por ejemplo RTX 4090) la carga seria minima y no aportaria un beneficio significativo respecto a CPU.
- Cabe en cualquier GPU consumer e incluso en dispositivos embebidos, dada la cuantizacion int8 y el formato ONNX.
- Opciones de despliegue: `onnxruntime` (Python) segun las instrucciones del autor, con dependencias `soundfile`, `numpy`, `opencc-python-reimplemented` y `ToJyutping`. No se mencionan vLLM, TGI, llama.cpp ni Ollama (no aplicables a un modelo TTS de este tipo).
- Latencia y throughput: no disponibles; no se han publicado mediciones.

Instalacion y uso segun el autor:

```
pip install onnxruntime soundfile numpy opencc-python-reimplemented ToJyutping
python synth.py "你今日食咗飯未呀？" out.wav
```

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| kuih-tts-yeeling-cantonese-9mb-v0.1 | 9,27 MB int8 ONNX | no disponible | yue | CC-BY-4.0 | Voz femenina unica, estado inicial, sin benchmarks publicados |
| OmniVoice base (`k2-fsa/OmniVoice`) | no disponible | no disponible | yue y otros | no disponible | Usado como profesor en este modelo |
| SenseVoiceSmall (`iic/SenseVoiceSmall`) | no disponible | no disponible | yue y otros | no disponible | Usado como validador (ASR), no es TTS |
| Yeeling (rojak) / Yeelian (hokkien) | no disponible | no disponible | multi-idioma | no disponible | Alternativas mencionadas por el autor para ingles, malayo, mandarin y hokkien |

No se dispone de datos suficientes para una comparativa detallada con modelos TTS de tamano o tarea equivalente en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de una sola voz femenina; no permite clonacion ni seleccion de voces.
- Soporta exclusivamente cantonés; no habla ingles, malayo, mandarin ni hokkien.
- La model card advierte de que el audio "nunca ha sido comprobado de oido por el propietario" ("Not yet ear-checked by the owner"), por lo que la calidad real no esta verificada.
- No hay benchmarks publicados; el benchmark de error de caracteres sobre 125 frases esta pendiente.
- No se describen sesgos conocidos, pero al derivarse de un profesor (OmniVoice) y de un corpus concreto (`leeduckgo/cantonese-life-scenarios-corpus`), puede heredar sus sesgos y limitaciones.
- Riesgo de alucinacion fonetica o de errores de pronunciacion no cuantificado.
- El front-end depende de OpenCC y ToJyutping, con dependencias externas que pueden introducir errores en hanzi poco frecuentes o variantes.
- Licencia CC-BY-4.0: permite uso comercial y modificacion, pero exige atribucion al autor y a las fuentes (OmniVoice, SenseVoiceSmall, corpus de entrenamiento) y la comparticion bajo la misma licencia.
- Version v0.1 de un modelo con 0 descargas y 0 likes; no hay evidencia de uso en produccion ni mantenimiento a largo plazo.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kuih-tts-yeeling-cantonese-9mb-v0.1
- Muestras de audio: https://huggingface.co/Suarify/kuih-tts-yeeling-cantonese-9mb-v0.1/resolve/main/samples/01_HK.wav (y siguientes, 01 a 10)
- OmniVoice (profesor): `k2-fsa/OmniVoice`, referencia de la model card
- SenseVoiceSmall (validador ASR): `iic/SenseVoiceSmall`, referencia de la model card
- Corpus de entrenamiento: `leeduckgo/cantonese-life-scenarios-corpus` (CC-BY-4.0), referencia de la model card
- ToJyutping y OpenCC: librerias citadas en la model card, sin URL explicita
- Repositorios y papers: no disponible en la informacion proporcionada
