# Siro0202/ming-image-p150a

## Resumen

Ming-Image p150a es un port en codigo de Ming-Image-0.2-Design (originalmente de inclusionAI) para ejecutar generacion de imagenes texto-a-imagen sobre una unica tarjeta Tenstorrent Blackhole p150a. No redistribuye un checkpoint convertido: el repositorio contiene unicamente el codigo que descarga los safetensors y el tokenizer originales y los ejecuta mediante TTNN, por lo que el proceso requiere descargar unos 53 GB de pesos. El autor es Siro0202 y la publicacion es del 27 de diciembre de 2026, con actualizacion el 29 de diciembre de 2026.

El objetivo es demostrar inferencia 2048x2048 sobre hardware acelerador no-GPU (Tenstorrent) con un rendimiento medido de 16,9 a 19,6 segundos por imagen en proceso residente con kernels calientes, frente a 20,4-23,1 s sin la optimizacion de omision de pasos. En una ejecucion aislada de un solo prompt el coste es mucho mayor (unos 48 s con cache de pesos preparada y unos 2,3 minutos sin ella, sin contar la apertura de la tarjeta) porque incluye la carga de pesos.

El repositorio tiene 0 descargas y 0 likes, ocupa 0,0 GB y se publica bajo licencia Apache-2.0. Esta orientado a desarrolladores con acceso a una tarjeta p150a y al stack TTNN 0.82.0 con firmware 19.17.1, no a usuarios que busquen inferencia en GPU o en servicios alojados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion texto-a-imagen (muestreador Euler; no se detalla si backbone UNet o DiT) basada en Ming-Image-0.2-Design |
| Parametros totales | no disponible |
| Parametros activos | no aplica / no disponible |
| Longitud de contexto | no disponible (limite de prompt: 766 tokens incluyendo 26 del plantilla de chat fija) |
| Tipos de cuantizacion | no disponible (se cargan los safetensors originales; no se documentan formatos cuantizados alternativos) |
| Idiomas soportados | en, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors originales sin convertir (16 ficheros de tensores, indices y tokenizer, 53 GB) |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna del modelo, solo que se trata de un port de Ming-Image-0.2-Design que lee los safetensors y el tokenizer originales y ejecuta el muestreo con el muestreador Euler (en modo mock se ejecutan 11 pasos de forward, con la etiqueta de muestreo "ras314-f1011-m5"). El codigo implementa un pipeline texto-a-imagen que genera PNG RGBA a partir de texto, con plantilla de chat fija de 26 tokens y marcadores de imagen reservados que no se admiten en el prompt.

No se describen datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO, por lo que estos datos se consideran no disponibles. La innovacion tecnica del trabajo es la propia implementacion (port) sobre Tenstorrent: cache de pesos preparada de 25 GB, omision de pasos opcional (que reduce el tiempo por imagen de 20,4-23,1 s a 16,9-19,6 s) y ejecucion de procesamiento por lotes de prompts en una misma sesion para amortizar la apertura de la tarjeta y la carga de pesos.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) con salida en PNG RGBA.
- Resoluciones configurables mediante `--size`, desde 1x1 hasta 4096x4096, con relaciones de aspecto entre 1:4 y 4:1; valor por defecto 2048x2048.
- Reproducibilidad mediante semilla entera (0 a 2^63-1) repetible para variaciones de un mismo prompt.
- Ejecucion por lotes: lista JSON de prompts con id, texto y semilla opcional, compartiendo tamano de imagen en toda la ejecucion.
- Multilingue limitado a ingles y coreano.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision de entrada, audio ni modo de pensamiento.

## Casos de uso

- Generacion de carteles y material promocional: con 2048x2048 y salida RGBA, el modelo permite crear carteles de conciertos o graficos de eventos con fondo transparente en una sola pasada, usando el modo por lotes para producir variantes de un mismo diseno.
- Produccion de ilustraciones editoriales para articulos o publicaciones en linea: se pueden lanzar varios prompts en un archivo JSON y obtener un conjunto coherente de imagenes en una sola ejecucion, amortizando la carga de pesos de 53 GB.
- Experimentacion academica con aceleradores Tenstorrent: el port sirve como banco de pruebas para medir latencia (16,9-19,6 s por imagen 2048x2048 en proceso residente) y comparar variantes de muestreo sobre la tarjeta p150a.
- Generacion de fondos y texturas en relacion de aspecto amplia (hasta 4:1 o 1:4): util para banners y cabeceras web donde no encaja una imagen cuadrada.
- Iteracion rapida sobre ideas visuales en un entorno de escritorio con un unico dispositivo: el control de semilla permite generar variaciones consistentes de un prompt sin salir de la misma sesion.
- Evaluacion de fiabilidad del port en entornos sin tarjeta: el modo `--mock` y la bateria de pytest permiten validar el esquema de ejecucion, la programacion del muestreador, las formas y el escritor de PNG en CPU antes de tocar hardware.
- Reproduccion de investigacion sobre modelos de difusion en hardware alternativo: dado que se ejecuta el modelo original sin conversion de checkpoint, es posible comparar resultados con la implementacion de referencia de inclusionAI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay datos de MMLU, HumanEval, GSM8K ni de metricas de calidad de imagen como FID o CLIP score).

Los unicos datos de rendimiento publicado son tiempos de ejecucion medidos en una p150a con 32 GB de memoria, 11x10 workers, firmware 19.17.1 y TTNN 0.82.0:

| Metrica | Valor |
|---|---|
| Tiempo por imagen 2048x2048 (proceso residente, con omision de pasos) | 16,9 - 19,6 s |
| Tiempo por imagen 2048x2048 (proceso residente, sin omision) | 20,4 - 23,1 s |
| Media calculada sobre | 41 prompts nuevos en proceso residente |
| Ejecucion de un solo prompt con cache de pesos preparada | aprox. 48 s |
| Ejecucion de un solo prompt sin cache de pesos | aprox. 2,3 min |
| Descarga de pesos originales | 53 GB (9 min a 100 MB/s, 70 min a 100 Mbit/s) |
| Preparacion de la cache de pesos | 25 GB, aprox. 7 min |
| Espacio en disco recomendado | 80 GB libres |

## Requisitos de hardware

- GPU/acelerador: una tarjeta Tenstorrent Blackhole p150a con driver de Tenstorrent funcional; el sistema medido tenia 32 GB de memoria de tarjeta, 11x10 workers, firmware 19.17.1 y TTNN 0.82.0.
- El dispositivo 0 debe reservarse al proceso: no debe ejecutarse junto a otro programa que use la tarjeta y las variables de simulador o de cluster simulado deben estar sin definir.
- No cabe en GPUs de consumo tipo RTX 4090: el port esta escrito sobre TTNN para Tenstorrent y no se documenta soporte para CUDA.
- Compilador: el paquete TTNN no incluye SFPI; en Debian o Ubuntu la primera ejecucion instala la version fijada 7.93.0 tras comprobar su SHA-256; en otros sistemas debe instalarse previamente en `/opt/tenstorrent/sfpi`.
- Entorno: Linux x86-64 con Python 3.12.
- Disco: 80 GB libres recomendados (53 GB de pesos originales mas 25 GB de cache y paquetes).
- Despliegue: no hay servidor de inferencia alojado ni servicio de trabajos; la unica via es el CLI `generate.py` con entrada `--prompt` o `--prompts`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 16,9-19,6 s por imagen 2048x2048 en proceso residente con omision de pasos; al ejecutar varias imagenes en una sola corrida se amortiza la apertura de tarjeta y la carga de pesos. Las mediciones de un solo prompt son aproximadas a partir del texto de la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ming-Image p150a (este) | no disponible | no disponible; salida por defecto 2048x2048 | 16,9-19,6 s por imagen 2048x2048 en p150a (proceso residente) | Apache-2.0 | Repositorio de solo codigo; requiere descargar 53 GB de pesos |
| Ming-Image-0.2-Design (inclusionAI) | no disponible | no disponible | no disponible | no disponible | Hugging Face: inclusionAI/Ming-Image-0.2-Design |
| Otros modelos texto-a-imagen (alternativas generalistas) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de parametros, contexto ni benchmarks para modelos similares en la informacion proporcionada; la unica alternativa identificable es el modelo original de inclusionAI del que este port deriva, y tampoco se documentan sus cifras en el material disponible.

## Limitaciones y advertencias

- Disponibilidad restringida: la model card indica que `Siro0202/ming-image-p150a` es una publicacion privada de solo codigo; ademas el repositorio ocupa 0,0 GB, por lo que los pesos deben descargarse aparte del modelo original de inclusionAI.
- La apertura directa de la tarjeta desde un proceso nuevo (como hace `generate.py`) no esta demostrada: en las pruebas del autor, las aperturas directas bloquearon la tarjeta. El codigo del modelo solo se confirmo en una tarjeta real a traves de un servidor de dispositivo persistente.
- `generate.py` solo se probo con mocks; el modo `--mock` ejecuta el muestreador Euler en CPU con un campo de velocidad sintetico y produce un patron de ruido, no imagenes reales.
- Riesgo de alucinacion visual y errores visibles: la model card muestra doce ejemplos con sus prompts y errores visibles, lo que sugiere que la calidad no es perfecta y que el modelo puede producir artefactos en determinados prompts.
- Cobertura limitada de idiomas: solo en y ko; no se documenta calidad en otros idiomas, incluido el espanol.
- Limite de prompt: maximo de 766 tokens incluyendo 26 del plantilla de chat; los prompts mas largos se rechazan, no se truncan; no se permiten marcadores de imagen reservados.
- Restricciones de entorno: no ejecutar junto a otro programa que use la tarjeta; parar ante errores de dispositivo e inspeccionar los logs del driver antes de reintentar; requiere sistema de archivos con hard links y no sobrescribe archivos de salida.
- Coste de puesta en marcha elevado: 80 GB de disco, descarga de 53 GB y preparacion de 25 GB de cache de pesos en la primera ejecucion.
- Licencia Apache-2.0: permite uso comercial, pero el fichero NOTICE puede contener terminos de terceros que deben revisarse antes de redistribuir.
- Sin datos de parametros, contexto ni cuantizaciones: no se puede estimar el coste de despliegue en otros aceleradores con la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Siro0202/ming-image-p150a
- Modelo original (inclusionAI): https://huggingface.co/inclusionAI/Ming-Image-0.2-Design
- Fichero LICENSE (referenciado en la model card): https://huggingface.co/Siro0202/ming-image-p150a/blob/main/LICENSE
- Fichero NOTICE (referenciado en la model card): https://huggingface.co/Siro0202/ming-image-p150a/blob/main/NOTICE
- README en coreano (referenciado en la model card): https://huggingface.co/Siro0202/ming-image-p150a/blob/main/README.ko.md
- Prompts de ejemplo de la galeria (referenciado en la model card): https://huggingface.co/Siro0202/ming-image-p150a/blob/main/examples.json
- Hashes SHA-256 de los tensores originales (referenciado en la model card): https://huggingface.co/Siro0202/ming-image-p150a/blob/main/evidence/originals.json
