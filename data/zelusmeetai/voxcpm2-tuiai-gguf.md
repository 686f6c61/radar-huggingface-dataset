# zelusmeetai/VoxCPM2-tuiai-GGUF

## Resumen

VoxCPM2-tuiai-GGUF es una cuantizacion en formato GGUF del modelo de sintesis de voz VoxCPM2, desarrollado originalmente por OpenBMB. La version aqui descrita la publica el usuario zelusmeetai como build especifico para la aplicacion Tui AI, orientada a clonacion de voz en dispositivo (on-device). El modelo resuelve el problema de generar habla natural a partir de texto con capacidad de clonacion de voz, empaquetado para ejecutarse en llama.cpp.

El modelo base VoxCPM2 es un sistema text-to-speech de aproximadamente 1.471 millones de parametros (1,47 B), lo que lo situa en la gama de modelos TTS de tamano medio que pueden ejecutarse en hardware de consumo tras cuantizacion. Esta build concreta ofrece un backbone en Q4_0 puro y un proyector multimodal (mmproj) en Q8_0 con el modulo AudioVAE mantenido en F32 para preservar la calidad de reconstruccion de audio.

La relevancia de esta ficha radica en que demuestra el flujo de cuantizacion de modelos TTS a GGUF para despliegue local, un area menos madura que la de los LLM de texto. La licencia Apache-2.0 del modelo base facilita su uso comercial, aunque esta publicacion concreta cuenta con cero descargas y cero likes en el momento de la consulta, lo que indica que es un artefacto reciente y poco validado por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Text-to-speech basada en el modelo OpenBMB VoxCPM2 (detalle interno no disponible) |
| Parametros totales | 1.471.744.128 (aprox. 1,47 B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Backbone Q4_0 (pure); mmproj Q8_0 con AudioVAE en F32 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dos ficheros: backbone y mmproj) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base VoxCPM2 mas alla de que se trata de un sistema text-to-speech. El repositorio incluye dos artefactos GGUF: un backbone cuantizado a Q4_0 puro y un fichero mmproj en Q8_0 en el que el modulo AudioVAE se conserva en F32. Este diseno sugiere una arquitectura con un componente de modelado linguistico/acustico (backbone) y un decodificador de audio (VAE) separado, tipico de pipelines TTS modernos, aunque la model card no confirma la topologia exacta.

El proceso de cuantizacion documentado es el siguiente: el backbone Q4_0 se obtiene del fichero VoxCPM2-Q8_0.gguf de ggml-org/VoxCPM2-GGUF (revision 7ea3060b) mediante `llama-quantize --allow-requantize --pure Q4_0`; el mmproj se deriva del fichero BF16 del mismo repositorio con `llama-quantize --tensor-type "vae=f32" Q8_0`. No se aportan datos sobre el dataset de entrenamiento original, numero de tokens, composicion ni si hubo RLHF o DPO. La build esta pensada para llama.cpp b12774.

## Capacidades

- Sintesis de voz a partir de texto (text-to-speech), segun el pipeline declarado.
- Clonacion de voz en dispositivo, segun indica la model card ("on-device voice cloning").
- Generacion de audio conversacional, segun el tag "conversational".
- Ejecucion local mediante llama.cpp, con ficheros GGUF separados para backbone y proyector multimodal.
- Compatibilidad declarada con endpoints (tag "endpoints_compatible").
- Soporte de tool calling: no disponible.
- Capacidades de agentes o razonamiento multi-paso: no aplicables (modelo TTS).
- Cobertura multilingue: no disponible.

## Casos de uso

- Clonacion de voz local en aplicaciones de escritorio: la build esta empaquetada para llama.cpp, de modo que puede integrarse en una app de escritorio que genere locuciones con una voz de referencia sin enviar audio a la nube, reduciendo riesgos de privacidad.
- Audiolibros y narracion automatizada: al ser un modelo TTS de 1,47 B cuantizado a Q4_0, permite generar narraciones largas en hardware modesto, manteniendo el AudioVAE en F32 para no degradar la calidad de reconstruccion.
- Asistentes de voz conversacionales: el tag "conversational" y la naturaleza TTS lo hacen adecuado para dar salida hablada a un asistente que ya gestione el dialogo con un LLM de texto aparte.
- Accesibilidad: generacion de voz para lectores de pantalla o interfaces para personas con discapacidad visual, ejecutandose en local sin dependencia de servicios externos.
- Prototipado de doblaje y contenido multimedia: permite generar pistas de voz de prueba con una voz clonada antes de contratar locucion profesional, gracias a la licencia Apache-2.0 que permite uso comercial.
- Investigacion en TTS y cuantizacion: sirve como caso de estudio del impacto de Q4_0 frente a Q8_0/BF16 en la calidad de audio, comparando el backbone cuantizado con el AudioVAE en F32.
- Integracion en pipelines de CI/CD para pruebas de audio: automatizar la generacion de muestras de voz en tests de integracion de aplicaciones de voz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas objetivas (MOS, WER, similitud de hablante) ni comparaciones con el modelo base sin cuantizar.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 2,1 GB, por lo que el backbone Q4_0 y el mmproj Q8_0 con VAE en F32 deberian caber en GPUs con 4 GB o mas de VRAM, aunque no se aportan mediciones oficiales.
- GPU recomendadas: no disponible de forma especifica; por tamano, cabe en GPUs de consumo como RTX 3060, RTX 4060 o superiores.
- Cabe en consumer GPU: si, previsiblemente en cualquier GPU con al menos 4 GB de VRAM; tambien podria ejecutarse en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp (build b12774 es la referenciada), y por extension los runners compatibles con GGUF y mmproj.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VoxCPM2-tuiai-GGUF (esta ficha) | 1,47 B | no disponible | GGUF (Q4_0 + mmproj Q8_0) | Apache-2.0 | Hugging Face, 0 descargas |
| openbmb/VoxCPM2 (modelo base) | 1,47 B | no disponible | safetensors (presumible) | Apache-2.0 | Hugging Face |
| ggml-org/VoxCPM2-GGUF | 1,47 B | no disponible | GGUF (Q8_0, BF16) | Apache-2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base, ya que la informacion proporcionada no incluye otros modelos TTS comparables con datos verificables.

## Limitaciones y advertencias

- Artefacto con cero descargas y cero likes: no hay evidencia de validacion por parte de la comunidad; conviene tratar la calidad como no verificada.
- No se documentan sesgos del modelo base ni del proceso de cuantizacion.
- Riesgo de alucinacion en TTS: puede generar prosodia incorrecta, artefactos o pronunciaciones erroneas, especialmente tras cuantizacion Q4_0.
- La cuantizacion Q4_0 del backbone puede degradar la calidad de audio respecto al modelo original; no se aportan comparativas objetivas.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingue.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda revisar la licencia del modelo base OpenBMB y del repositorio de origen (ggml-org/VoxCPM2-GGUF) por si hubiera terminos adicionales.
- Clonacion de voz: riesgo de uso indebido (suplantacion, deepfakes); requiere consentimiento explicito de la voz de referencia y controles de uso responsable.
- Dependencia de una build concreta de llama.cpp (b12774): la compatibilidad con versiones futuras no esta garantizada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zelusmeetai/VoxCPM2-tuiai-GGUF
- Modelo base: https://huggingface.co/openbmb/VoxCPM2
- Repositorio GGUF de origen: https://huggingface.co/ggml-org/VoxCPM2-GGUF
- Repositorio GitHub de OpenBMB VoxCPM: https://github.com/OpenBMB/VoxCPM
