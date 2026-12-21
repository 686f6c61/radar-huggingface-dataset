# StarpowerTechnology/wvy-skater-v1

## Resumen

WVY Skater v1 (checkpoint WVY13) es un modelo de lenguaje extremadamente pequeno (903.468 parametros) desarrollado por StarpowerTechnology, orientado a la generacion de respuestas conversacionales y animaciones HTML de skateboarding token a token. Su propuesta es un modelo artistico curado por humanos que aprende un estilo visual consistente y combinaciones de movimientos concretas, en lugar de competir en capacidades generales de lenguaje.

La arquitectura no es un transformer estandar: combina un codificador de prompt tipo transformer (heredado de la version v11), una LSTM bidireccional con cross-attention y un decodificador MLP autorregresivo. El vocabulario de salida tiene 1.836 tokens, incluidos 36 tokens numericos anadidos. El checkpoint se distribuye embebido en un archivo `chat.html` que ejecuta inferencia en CPU local mediante codigo propio, sin soporte para `AutoModel` de Transformers.

Su relevancia es acotada pero ilustrativa: demuestra que con menos de un millon de parametros y datos curados se puede generar contenido estructurado (HTML de animaciones de skate) con una tasa alta de coincidencia exacta en peticiones vistas durante el desarrollo, aunque con limitaciones severas de generalizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de prompt transformer (v11) + LSTM bidireccional con cross-attention + decodificador MLP autorregresivo |
| Parametros totales | 903.468 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se distribuye el checkpoint `model.safetensors` original) |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | `safetensors` (embebido en `chat.html`) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura hibrida poco convencional. La entrada se procesa con un codificador de prompt de tipo transformer (procedente de la iteracion v11), seguido de una LSTM bidireccional con mecanismo de cross-attention que aporta memoria secuencial sobre la peticion. La salida se genera con un decodificador MLP autorregresivo que emite tokens uno a uno sobre un vocabulario de 1.836 simbolos, de los cuales 36 son tokens numericos anadidos especificamente para representar valores numericos en las animaciones.

El entrenamiento se basa en datos "curados por artistas" orientados a un estilo visual consistente y a combinaciones de movimientos de skate. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Los metadatos del checkpoint contienen el vocabulario y los detalles de arquitectura. Los resultados de desarrollo (795 de 1.000 peticiones con coincidencia exacta completa) se usaron para iterar el modelo, lo que introduce un sesgo de evaluacion sobre datos de desarrollo.

## Capacidades

- Generacion de respuestas conversacionales breves en ingles.
- Generacion de animaciones HTML completas de skateboarding token a token, con renderizado via Three.js importado de un CDN.
- Representacion numerica de parametros de movimiento mediante 36 tokens numericos dedicados.
- Manejo de peticiones de trucos individuales (339 "singles" entrenados) y posturas (23 de 24 "stances" retenidas).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni modo de pensamiento.
- No tiene capacidades de vision ni audio.
- No es compatible con `AutoModel` de Transformers; requiere el codigo de inferencia incluido en `chat.html`.

## Casos de uso

- Generacion de animaciones HTML de skate para demos creativas: el modelo produce directamente el codigo HTML/JS de una animacion de un truco concreto, renderizable en navegador con Three.js. Es adecuado porque su entrenamiento esta especializado en este dominio y produce coincidencia exacta en la mayoria de trucos individuales.
- Prototipado de interfaces artisticas: sirve para explorar estilos visuales consistentes en paginas web generadas por modelo, gracias a la curacion de datos que fija un estilo unico.
- Educacion sobre modelos de lenguaje pequenos: con 903.468 parametros y arquitectura hibrida (transformer + LSTM + MLP), es un caso de estudio util para ensenar inferencia local en CPU y arquitecturas no estandar.
- Demostraciones offline en navegador: al ejecutarse en CPU y distribuirse como `chat.html` autocontenido, permite demos sin GPU ni conexion a servicios de inferencia (salvo el CDN de Three.js para el render).
- Generacion de contenido estructurado de dominio acotado: el enfoque de vocabulario reducido con tokens numericos es replicable para otros dominios donde la salida sigue un esquema fijo (coreografias, animaciones, secuencias de pasos).
- Evaluacion de generalizacion en modelos diminutos: util como referencia para medir cuanto generaliza un modelo sub-millon de parametros frente a peticiones fuera de distribucion (por ejemplo, peticiones de 7 o 9 trucos, que fallan la coincidencia exacta).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor reporta metricas propias de desarrollo:

| Metrica | Resultado |
|---|---|
| Peticiones de desarrollo con coincidencia exacta completa | 795 de 1.000 |
| Trucos individuales ("singles") entrenados con coincidencia | 339 de 339 |
| Posturas retenidas ("stances") con coincidencia | 23 de 24 |
| Peticiones de 7 y 9 trucos | Producen 5 movimientos y fallan la coincidencia exacta |
| Generacion de un hardflip completo | 9.287 tokens en ~4,54 s en Apple M4 con Node.js |

El autor advierte explicitamente que estas mediciones no establecen precision perfecta de animacion ni conversacion sin restricciones.

## Requisitos de hardware

- VRAM estimada: practicamente nula; el modelo (903.468 parametros) cabe en CPU y en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; el autor ejecuta inferencia en CPU. Funciona en Apple M4 (~4,54 s para 9.287 tokens en Node.js).
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, integradas) y en CPU de portatil.
- Opciones de despliegue: unicamente el codigo de inferencia propio incluido en `chat.html`; no es compatible con vLLM, llama.cpp, Ollama ni TGI, ni con `AutoModel` de Transformers.
- Latencia y throughput: ~4,54 s para 9.287 tokens en Apple M4 con Node.js; la velocidad en navegador varia segun el autor.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (modelos artisticos sub-millon de parametros especializados en generacion de animaciones HTML). Como referencia de escala, cualquier modelo de lenguaje generalista minimo (por ejemplo, modelos de menos de 100 millones de parametros) supera ampliamente los 903.468 parametros de este checkpoint, pero no existe una comparativa publicada con alternativas equivalentes en dominio.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; conviene contactar con el autor antes de cualquier uso en produccion.
- Evaluacion sesgada: las metricas de desarrollo (795/1.000) se obtuvieron sobre datos que informaron las iteraciones del modelo, por lo que no reflejan rendimiento en distribucion no vista.
- Generalizacion limitada: las peticiones de 7 y 9 trucos fallan la coincidencia exacta y producen solo 5 movimientos.
- Solo ingles: el vocabulario y los datos estan en ingles.
- Contexto no documentado: se desconoce la longitud maxima de contexto soportada.
- Riesgo de alucinacion en conversacion: el autor indica que los resultados no establecen conversacion sin restricciones; el modelo esta especializado en un dominio muy acotado.
- Dependencia externa: el renderizado de la animacion importa Three.js desde un CDN, lo que requiere conectividad para la previsualizacion.
- Inferencia no estandar: no se puede cargar con `AutoModel` ni con runners habituales; el despliegue esta atado al codigo de `chat.html`.
- Sin soporte de agentes, tool calling ni razonamiento multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/StarpowerTechnology/wvy-skater-v1
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/StarpowerTechnology/WVY-Skater-v1
