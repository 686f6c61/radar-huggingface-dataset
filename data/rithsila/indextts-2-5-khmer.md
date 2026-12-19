# rithsila/indextts-2.5-khmer

## Resumen

`rithsila/indextts-2.5-khmer` es un modelo de síntesis de voz (text-to-speech) obtenido mediante ajuste fino completo (*full fine-tune*) del modelo base `IndexTeam/IndexTTS-2.5`, publicado por el usuario `rithsila` en Hugging Face. Su objetivo es extender las capacidades de IndexTTS-2.5 al idioma jemer (camboyano, código `km`), manteniendo el soporte original para chino (`zh`) e inglés (`en`). El modelo se presenta como un sistema TTS *zero-shot* con clonación de voz, es decir, capaz de sintetizar habla en una voz de referencia a partir de un audio de muestra sin necesidad de reentrenamiento.

El modelo resuelve el problema de la escasez de sistemas TTS de calidad para jemer, un idioma de bajos recursos en el ámbito del habla, aprovechando el conocimiento multilingüe y la arquitectura del modelo base IndexTTS-2.5. La relevancia actual radica en que permite generar voz natural en jemer con clonación de hablante, algo poco común en el ecosistema open source. El repositorio ocupa 13 GB y el acceso está restringido (*gated*), por lo que es necesario aceptar las condiciones en Hugging Face antes de descargarlo.

La información pública disponible sobre esta ficha es limitada: no se detallan parámetros, longitud de contexto ni resultados de benchmarks, y la licencia no está especificada en los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS basado en el modelo base IndexTTS-2.5 (arquitectura interna no detallada en la información disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | jemer (`km`), chino (`zh`), inglés (`en`) |
| Licencia | no disponible |
| Formato de pesos | no disponible (repositorio de 13,0 GB en PyTorch; librería `indextts`) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo (*full fine-tune*) de `IndexTeam/IndexTTS-2.5`, un sistema de síntesis de voz *zero-shot* con clonación de voz. No se especifica en la información disponible la arquitectura interna del modelo base (tipo de backbone, códecs de audio, duración del contexto o mecanismos de condicionamiento de hablante), por lo que no es posible detallar componentes concretos como decodificación especulativa o atención lineal.

El entrenamiento se realizó sobre tres conjuntos de datos identificados en las etiquetas del repositorio: `NTQAI/nxkmer-tts-450` (dataset específico de TTS en jemer), `google/fleurs` (corpus multilingüe de habla) y `amphion/Emilia-Dataset` (dataset de habla de gran escala). No se indica el número de tokens, horas de audio, composición exacta ni si se aplicaron técnicas de alineamiento preferencial (RLHF/DPO). El repositorio referencia el artículo `arxiv:2601.03888`, presumiblemente asociado al modelo base IndexTTS-2.5, aunque su contenido no se detalla en la información proporcionada.

## Capacidades

- Síntesis de voz (*text-to-speech*) en jemer, chino e inglés.
- Clonación de voz *zero-shot*: generación de habla en la voz de un hablante de referencia a partir de un audio de muestra.
- Ajuste fino completo sobre el modelo base, orientado a mejorar la cobertura del jemer.
- Integración con la librería `indextts` y el pipeline `text-to-speech` de Hugging Face.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada más allá de la propia tarea TTS.

## Casos de uso

- **Locución y doblaje en jemer**: el modelo permite generar voz en jemer con una voz de referencia concreta, útil para doblar vídeos, audiolibros o contenidos educativos dirigidos al mercado camboyano, donde la oferta de TTS de calidad es escasa.
- **Clonación de voz para accesibilidad**: personas con pérdida del habla pueden clonar su propia voz a partir de grabaciones previas y utilizarla en lectores de pantalla o comunicadores aumentativos, gracias a la capacidad *zero-shot* de clonación.
- **Asistentes de voz y atención al cliente**: integración en sistemas de respuesta por voz en jemer, generando respuestas en una voz consistente con la marca mediante un audio de referencia.
- **Generación de contenido multilingüe**: al soportar jemer, chino e inglés, el modelo puede emplearse en la producción de materiales formativos o corporativos que requieran las tres lenguas con una misma identidad vocal.
- **Prototipado de interfaces conversacionales**: desarrolladores que construyan asistentes o *chatbots* de voz en jemer pueden usar el modelo para validar la experiencia de usuario antes de contratar servicios de voz comerciales.
- **Investigación en TTS de bajos recursos**: el modelo sirve como punto de partida para experimentos de adaptación de TTS a idiomas con pocos datos, dado que documenta el uso de FLEURS, Emilia y un dataset específico de jemer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible. El repositorio ocupa 13,0 GB, lo que sugiere un modelo de tamaño considerable, pero no se especifica el peso real de los parámetros ni los requisitos mínimos.
- **GPU recomendadas**: no disponible.
- **Compatibilidad con GPU de consumo**: no disponible; no puede confirmarse si cabe en tarjetas como RTX 4090 o RTX 3090.
- **Opciones de despliegue**: la librería indicada es `indextts`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (estas herramientas están orientadas a modelos de lenguaje, no a TTS).
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas que permitan una comparación cuantitativa fiable con alternativas como XTTS-v2, Bark, F5-TTS o el propio IndexTTS-2.5. La comparación cualitativa se limita a lo siguiente:

| Modelo | Idiomas | Clonación zero-shot | Licencia | Disponibilidad |
|---|---|---|---|---|
| rithsila/indextts-2.5-khmer | km, zh, en | Sí (según etiquetas) | no disponible | Gated en Hugging Face |
| IndexTeam/IndexTTS-2.5 (base) | no disponible en esta ficha | Sí | no disponible | Hugging Face |
| Alternativas TTS multilingües (XTTS-v2, F5-TTS) | variable | variable | variable | Hugging Face |

No se dispone de datos suficientes para comparar parámetros, contexto ni rendimiento con rigor.

## Limitaciones y advertencias

- **Licencia no especificada**: no se indica la licencia del modelo, por lo que el uso comercial no puede confirmarse y requiere consultar con el autor antes de desplegarlo en producción.
- **Acceso restringido**: el repositorio es *gated*; es necesario aceptar condiciones en Hugging Face para descargar los pesos.
- **Información técnica incompleta**: no se documentan parámetros, contexto, cuantizaciones ni benchmarks, lo que dificulta evaluar su calidad frente a alternativas.
- **Riesgo de alucinación y artefactos de audio**: como todo modelo TTS, puede producir pronunciaciones incorrectas, artefactos o inestabilidad en textos largos o con caracteres poco frecuentes en jemer.
- **Sesgos de voz**: la calidad de la clonación depende de la muestra de referencia; voces con acentos, ruido o grabaciones de baja calidad pueden degradar el resultado.
- **Cobertura lingüística limitada**: solo se declaran jemer, chino e inglés; no hay garantía de comportamiento correcto en otros idiomas.
- **Uso responsable de la clonación**: la capacidad de clonar voces plantea riesgos de suplantación; debe emplearse con consentimiento del hablante y conforme a la normativa aplicable.
- **Madurez del repositorio**: con 0 descargas y 0 *likes* en el momento de la consulta, no hay evidencia pública de validación por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rithsila/indextts-2.5-khmer
- Modelo base: https://huggingface.co/IndexTeam/IndexTTS-2.5
- Artículo referenciado: https://arxiv.org/abs/2601.03888
- Dataset NTQAI/nxkmer-tts-450: https://huggingface.co/datasets/NTQAI/nxkmer-tts-450
- Dataset google/fleurs: https://huggingface.co/datasets/google/fleurs
- Dataset amphion/Emilia-Dataset: https://huggingface.co/datasets/amphion/Emilia-Dataset
