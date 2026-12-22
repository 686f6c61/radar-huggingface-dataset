# Tbss7/qwen2.5-0.5b-funcoes-ptbr-lora

## Resumen

`qwen2.5-0.5b-funcoes-ptbr-lora` es un adaptador LoRA publicado por el usuario Tbss7 sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct, orientado a function calling en portugues de Brasil. El adaptador ensena al modelo a decidir, a partir de una peticion en portugues, si debe invocar una de cuatro herramientas de consulta de datos publicos brasilenos (`consultar_cep`, `consultar_cnpj`, `cotacao_cambio`, `listar_feriados`) o responder en texto plano. El proyecto se declara explicitamente como estudio y no apto para produccion.

La relevancia practica reside en el coste: se trata de un adaptador de rango 16 sobre un modelo de 0,5B parametros, entrenado en unos 31 minutos en una GPU T4 gratuita de Colab. Sirve como referencia reproducible de un pipeline completo de SFT con LoRA y TRL para una tarea acotada de tool calling, con una evaluacion honesta que separa conjunto de desarrollo e independiente.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y un tamano de 0,0 GB, lo que sugiere que los pesos del adaptador pueden no estar subidos o son de pocos megabytes; el autor indica que hay que descargar tambien `ferramentas.json` del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-0.5B-Instruct) con adaptador LoRA |
| Parametros totales | 0,5B en el modelo base; adaptador LoRA con r=16, alpha=32 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | No disponible; el ejemplo de uso carga el base en float32 |
| Idiomas soportados | pt (portugues) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA), libreria peft |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5B parametros. El entrenamiento es SFT con LoRA mediante TRL 1.20.0, transformers 5.27.1 y PEFT 0.22.0: rango 16, alpha 32, todas las capas lineales, tasa de aprendizaje 2e-4 con decaimiento coseno, 4 epocas, batch efectivo 16 y precision fp16. El coste reportado es de unos 31 minutos en una GPU T4.

Los datos de entrenamiento son 1.950 ejemplos sinteticos generados con plantillas, con ruido de tecleo, verificados por codigo (llamada valida, sin duplicados, sin repetir el test). Un tercio de los ejemplos corresponde a casos en los que la accion correcta es no invocar ninguna herramienta. Hay ademas un conjunto de desarrollo de 120 frases redactadas con ayuda de IA y revisadas por el autor, y un conjunto de test independiente de 39 frases escritas por terceros y no publicadas. El autor indica que el codigo y los datos sinteticos se elaboraron con ayuda de un asistente de IA.

## Capacidades

- Generacion de texto en portugues y decision de invocar herramienta o responder en texto.
- Function calling restringido a cuatro herramientas: `consultar_cep` (argumento `cep`, 8 digitos), `consultar_cnpj` (`cnpj`, 14 digitos), `cotacao_cambio` (`moeda` entre USD, EUR, GBP, JPY, CHF, CAD, AUD, DKK, NOK, SEK; `data` en formato AAAA-MM-DD y dia util) y `listar_feriados` (`ano` entre 1900 y 2199).
- Deteccion de peticiones que no requieren herramienta y de datos incompletos o invalidos, en cuyo caso pide al usuario.
- Formato de llamada compatible con el chat template de Qwen con parametro `tools`.
- No genera el resultado de la consulta: solo emite la llamada; la ejecucion y la respuesta final son responsabilidad del codigo del cliente.
- Capacidades multilingues: solo portugues; una herramienta por frase.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Prototipo de asistente de consulta de datos publicos brasilenos: se integra el adaptador en un pipeline que recibe la peticion del usuario, deja que el modelo emita la llamada y ejecuta la API correspondiente (BrasilAPI u otra) para devolver el resultado. Es adecuado por el bajo coste de inferencia de un modelo de 0,5B.
- Estudio academico de SFT con LoRA para tool calling: el repositorio documenta receta, hiperparametros, datos sinteticos y evaluacion en desarrollo e independiente, lo que lo convierte en una referencia reproducible para comparar tecnicas de generacion de datos.
- Filtro de intencion en un chatbot: el modelo puede actuar como clasificador previo que decide si una frase requiere consulta externa o respuesta conversacional, con un coste minimo en CPU o GPU de gama baja.
- Validacion de formato de argumentos en un pipeline de agentes: al emitir llamadas estructuradas con argumentos tipados (CEP de 8 digitos, CNPJ de 14, fechas ISO), sirve como capa de extraccion de entidades antes de llamar a servicios internos.
- Formacion y demostracion en entornos educativos: el entrenamiento completo cabe en una T4 gratuita en media hora, lo que permite usarlo como ejercicio practico de fine-tuning con PEFT y TRL.
- Base para adaptar a otros dominios: la receta (LoRA r=16 sobre Qwen2.5-0.5B-Instruct con datos sinteticos verificados por codigo) es reutilizable para nuevas herramientas o idiomas cambiando el esquema de herramientas y el prompt de sistema.
- Evaluacion comparativa de robustez ante ruido de tecleo: los datos de entrenamiento incluyen ruido de digitacion, por lo que el adaptador puede emplearse para medir la tolerancia de modelos pequenos a entradas mal escritas en tareas de extraccion.

## Benchmarks y rendimiento

Metrica: acierto exacto, entendido como nombre de funcion y argumentos identicos a lo esperado, y respuesta en texto cuando no procede llamar.

| Version | Test de desarrollo (120) | Test independiente (39) |
|---|---|---|
| Sin entrenamiento | 32,5% | 41% (16/39) |
| Receta estandar, 2 epocas | 94,2% | 90% (35/39) |
| + ejemplos de dato invalido | 95,0% | 90% (35/39) |
| + 4 epocas (este adaptador) | 97,5% | 87% (34/39) |

El autor advierte que el conjunto de desarrollo se consulto en cada ronda para decidir el siguiente cambio, por lo que el 97,5% es optimista, y que el test independiente es pequeno (margen de unos 10 puntos) y no distingue entre las tres versiones entrenadas.

## Requisitos de hardware

- VRAM estimada: el ejemplo oficial carga el modelo base en float32, lo que ronda 2 GB de pesos para 0,5B parametros mas overhead de activaciones; en fp16 o bf16 baja a aproximadamente 1 GB.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas es suficiente; el propio entrenamiento se realizo en una T4 de Colab gratuita en unos 31 minutos.
- Cabe en GPU consumer: si, incluidas GTX 1650, RTX 3050, RTX 3060 y superiores.
- Opciones de despliegue: transformers con peft para cargar el adaptador; para produccion se puede fusionar el adaptador en el base y servir con vLLM, TGI o llama.cpp tras conversion a GGUF. No se documenta compatibilidad especifica con Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota de configuracion: el autor recomienda `repetition_penalty=1.0`, porque el valor por defecto de Qwen (1.1) penaliza digitos repetidos y perjudica la generacion de CEP, CNPJ y fechas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tbss7/qwen2.5-0.5b-funcoes-ptbr-lora | 0,5B base + LoRA r=16 | No disponible | Function calling en pt-BR, 4 herramientas | apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5B | No disponible en esta ficha | Instrucciones generales, multilingue | apache-2.0 | Hugging Face, ampliamente usado |
| Qwen2.5-1.5B-Instruct | 1,5B | No disponible en esta ficha | Instrucciones generales, mejor tool calling nativo | apache-2.0 | Hugging Face |
| Qwen2.5-3B-Instruct | 3B | No disponible en esta ficha | Instrucciones generales, tool calling nativo | apache-2.0 | Hugging Face |

La comparativa se limita a la familia Qwen2.5 porque la informacion proporcionada no incluye datos de otros adaptadores de function calling en portugues. No se dispone de resultados de benchmarks de los modelos de la tabla distintos del adaptador.

## Limitaciones y advertencias

- Proyecto de estudio: el autor declara explicitamente que no esta listo para produccion.
- Las respuestas en texto no son fiables: el modelo no busca informacion y puede inventar hechos (poblacion de ciudades, datos generales) o responder fuera de tema. La metrica de acierto solo comprueba que no se invoco la herramienta, no la calidad del texto.
- No devuelve el resultado de la consulta: el codigo del cliente debe llamar a la API y construir la respuesta final.
- Errores de calendario: falla en calculos de fin de semana, expresiones como "sexta pasada" o "proximo feriado", y puede rechazar fechas validas sin cero inicial (por ejemplo 3/12) o llamar con una fecha futura.
- Puede invocar la herramienta con un CEP con digitos de menos o corregir silenciosamente una fecha inexistente.
- Cobertura restringida: solo conoce las cuatro herramientas, en portugues y una por frase.
- La ejecucion real de las llamadas contra BrasilAPI no fue probada.
- Riesgo de alucinacion en los argumentos: el autor recomienda validar los argumentos en el codigo antes de consultar la API.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el estado de prototipo y las limitaciones anteriores desaconsejan ese uso sin validacion adicional.
- Repositorio sin descargas ni likes y con tamano de 0,0 GB; conviene verificar que los pesos del adaptador y `ferramentas.json` estan realmente subidos antes de intentar cargarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tbss7/qwen2.5-0.5b-funcoes-ptbr-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Archivo de herramientas del repositorio: https://huggingface.co/Tbss7/qwen2.5-0.5b-funcoes-ptbr-lora/blob/main/ferramentas.json
- No se han encontrado otros enlaces (paper, blog, repositorio de codigo o demo) en la informacion proporcionada.
