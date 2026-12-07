# seeyouspace0/clean-chat-analyze-classifier

## Resumen

clean-chat-analyze-classifier es un clasificador de texto multietiqueta en coreano, ajustado a partir de beomi/KcELECTRA-base, que detecta seis tipos de expresiones maliciosas en una unica frase de chat del videojuego League of Legends: profanity (lenguaje soez), family_insult (insulto a familiares), sexual_harassment (acoso sexual), blame (culpar), instigation (instigacion) y threat (amenaza). Lo desarrolla el usuario seeyouspace0 como modulo `analyze` de la aplicacion de demostracion Clean Chat, donde se combina con reglas lexicas para asignar un nivel de gravedad L0-L3.

El modelo no esta pensado para funcionar de forma autonoma: la model card indica explicitamente que debe integrarse con un sistema de reglas que determine la calificacion final. Su relevancia practica esta en el contexto de moderacion de comunidades de videojuegos en coreano, un dominio con jerga muy especifica y con tecnicas de evasion como el uso de consonantes iniciales (choseong), que el modelo asume ya normalizadas en una etapa previa.

Se trata de un fine-tuning de un encoder ELECTRA de 109 millones de parametros con una ventana de entrada de 64 tokens. El entrenamiento se hizo exclusivamente con 2.370 frases sinteticas generadas por IA, sin corpus publicos ni chats reales, y el autor lo describe como un modelo para una demo de dos semanas, no para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ELECTRA (encoder transformer discriminativo), base KcELECTRA |
| Parametros totales | 109.085.958 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64 tokens de entrada |
| Tipos de cuantizacion | ONNX y safetensors disponibles; no se documentan variantes GGUF ni cuantizaciones de 4/8 bits |
| Idiomas soportados | Coreano (ko) |
| Licencia | no disponible (el modelo base KcELECTRA-base es MIT) |
| Formato de pesos | safetensors, ONNX |
| Tarea | Clasificacion de texto multietiqueta (6 etiquetas, activacion sigmoide) |
| Token de pooling | Token indice 0 (no [CLS]), segun configuracion del tokenizador KcELECTRA |
| Tamano del repositorio | 0,9 GB |
| Fecha de creacion | 2026-11-27 |

## Arquitectura y entrenamiento

El modelo es un ELECTRA en configuracion base, con 109 millones de parametros, heredado de beomi/KcELECTRA-base, un checkpoint preentrenado especificamente sobre texto coreano. La cabeza de clasificacion es multietiqueta: produce seis logits independientes que se pasan por una sigmoide, de modo que una misma frase puede activar varias categorias a la vez (por ejemplo, insulto a familiares y amenaza). La representacion de la frase se extrae del token de indice 0 en lugar del token [CLS], siguiendo la configuracion del tokenizador de KcELECTRA con la que se entreno.

El ajuste fino se realizo sobre 2.370 frases sinteticas escritas por Claude bajo especificacion (2.014 de entrenamiento y 356 de validacion), sin uso de corpus publicos ni de chats reales de usuarios. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa; al ser un encoder de clasificacion, no genera texto. La innovacion principal del sistema no esta en el modelo sino en su integracion: el clasificador se combina con reglas lexicas y con un paso previo de normalizacion que restaura las formas originales de las evasiones con consonantes iniciales.

## Capacidades

- Clasificacion multietiqueta de una sola frase coreana en seis categorias de toxicidad: profanity, family_insult, sexual_harassment, blame, instigation y threat.
- Deteccion simultanea de varias categorias en la misma frase gracias a la activacion sigmoide independiente por etiqueta.
- Asignacion de niveles de gravedad L0-L3 cuando se combina con el sistema de reglas de Clean Chat.
- Procesamiento de entradas de hasta 64 tokens, suficiente para una linea de chat de videojuego.
- Especializacion en el registro linguistico del chat de League of Legends en coreano.
- Exportacion a ONNX para inferencia ligera.
- No soporta generacion de texto, tool calling, razonamiento multi-paso, vision ni audio.

## Casos de uso

- Moderacion en tiempo real de chat de videojuegos: el modelo clasifica cada linea del chat de una partida y, combinado con las reglas del sistema Clean Chat, asigna un nivel L0-L3 que permite filtrar o marcar mensajes antes de que lleguen al resto de jugadores.
- Filtro previo en herramientas de comunidad: integrado como primera capa de un pipeline de moderacion en Discord o foros de habla coreana, reduce el volumen de mensajes que un moderador humano debe revisar.
- Investigacion sobre toxicidad en videojuegos: sirve como baseline para estudiar la distribucion de tipos de agresion verbal en corpus de chat de League of Legends en coreano.
- Prototipado de sistemas de moderacion: su tamano reducido (109 millones de parametros) y su exportacion a ONNX permiten desplegarlo en entornos con recursos limitados para validar una arquitectura de moderacion antes de invertir en un modelo mayor.
- Educacion y concienciacion: una demo que muestre al jugador que tipo de expresion ha escrito y por que se considera toxica, con las seis categorias como explicacion granular.
- Anotacion asistida de corpus: como preetiquetador para acelerar el etiquetado humano de conversaciones coreanas, revisando despues las predicciones del modelo.

## Benchmarks y rendimiento

La model card reporta una evaluacion sobre un conjunto sellado de 200 frases escritas por un autor independiente que no vio los datos de entrenamiento, combinando el modelo con las reglas:

| Metrica | Solo reglas | Reglas + modelo |
|---|---|---|
| Precision de nivel (L0-L3) | 56,0 % | 89,5 % |
| Recall de frases maliciosas | 40,4 % | 91,2 % |
| Tasa de falsos positivos en frases normales | 8,3 % | 14,6 % |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las frases de evaluacion tambien fueron generadas por IA, por lo que el autor advierte que el rendimiento sobre chat humano real sera previsiblemente inferior.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,45 GB solo para los pesos (109 millones de parametros); en fp16, unos 0,22 GB.
- Cabe holgadamente en cualquier GPU de consumo, incluidas GTX 1060, RTX 3060, RTX 4060 o superiores, e incluso en CPU para cargas moderadas.
- Despliegue recomendado mediante ONNX Runtime o Transformers con PyTorch; tambien es viable con Text Embeddings Inference o un servidor HTTP ligero.
- No se documentan latencias ni throughput medidos. Dado el tamano y la ventana de 64 tokens, la inferencia por frase es del orden de milisegundos en GPU moderna y de decenas de milisegundos en CPU.
- No requiere vLLM ni llama.cpp, al no ser un modelo generativo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Tarea | Licencia |
|---|---|---|---|---|---|
| clean-chat-analyze-classifier | 109 M | 64 tokens | Coreano | Toxicidad multietiqueta (6 clases) | no disponible |
| beomi/KcELECTRA-base | 109 M | 512 tokens | Coreano | Encoder preentrenado, sin cabeza de clasificacion | MIT |
| Monolingues coreanos de toxicidad en Hugging Face | no disponible | no disponible | Coreano | Clasificacion binaria o multietiqueta | variable |

No se dispone de datos de benchmarks comparativos con otros clasificadores de toxicidad coreanos en la informacion proporcionada, por lo que la comparacion se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- El entrenamiento y la evaluacion usan exclusivamente frases sinteticas generadas por IA; el rendimiento sobre chat humano real sera inferior al reportado.
- La tasa de falsos positivos sobre frases normales es del 14,6 %: aproximadamente una de cada siete frases no toxicas se marca como maliciosa.
- El modelo falla en aproximadamente uno de cada tres casos de ironia o sarcasmo encubierto.
- Esta especializado en el registro del chat de League of Legends en coreano y no es adecuado para otros dominios ni para otros idiomas.
- Asume que las evasiones con consonantes iniciales ya han sido normalizadas por una etapa previa; sin ese preprocesado su rendimiento cae.
- La licencia no esta declarada en la model card, lo que impide confirmar las condiciones de uso comercial; el modelo base KcELECTRA-base es MIT, pero el fine-tuning no hereda automaticamente esa licencia de forma explicita.
- El propio autor advierte que es un modelo para una demo de dos semanas y que no debe usarse para sancionar o denunciar personas de forma automatica.
- No debe usarse como unico criterio de moderacion: la model card lo disena como complemento de un sistema de reglas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/seeyouspace0/clean-chat-analyze-classifier
- Modelo base KcELECTRA-base: https://huggingface.co/beomi/KcELECTRA-base
- Repositorio de la aplicacion Clean Chat: https://github.com/makerspaceSiwoo/clean-chat
