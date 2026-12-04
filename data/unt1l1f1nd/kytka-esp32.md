# Unt1l1f1nd/kytka-esp32

## Resumen

kytka es un modelo de lenguaje en miniatura de aproximadamente 1 millón de parámetros, diseñado para ejecutarse íntegramente en un microcontrolador ESP32-S3. Lo desarrolla Unt1l1f1nd como robot de ejemplo de la lección 6 del curso "AI in your hand", y su función es convertir una frase corta en checo en un pequeño programa que el chip interpreta para controlar componentes físicos: un sensor de humedad SHT40, un servo, un zumbador y una pantalla.

El modelo no es un asistente conversacional generalista, sino un traductor de intenciones a acciones ("tricks") con un vocabulario deliberadamente cerrado: siete habilidades, cada una con una docena aproximada de formas de pedirla. Se entrenó desde cero en menos de un minuto sobre una GPU gratuita de Colab, lo que lo convierte en un ejemplo didáctico de entrenamiento y despliegue de extremo a extremo en hardware embebido.

Su relevancia es fundamentalmente educativa y de investigación aplicada: demuestra que un transformer minúsculo puede ejecutarse en un ESP32-S3 sin conexión a red, con latencia de microcontrolador y sin dependencias de servidor. La información disponible sobre arquitectura interna, tokenizador y datos de entrenamiento es muy limitada; los datos que figuran a continuación proceden exclusivamente de la model card y de los repositorios enlazados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer minúsculo (detalles de capas y atencion no disponibles) |
| Parametros totales | Aproximadamente 1 millon |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos pensados para ejecucion en ESP32-S3) |
| Idiomas soportados | Checo (cs) |
| Licencia | MIT |
| Formato de pesos | No disponible (runtime de slvDev/esp32-ai) |

## Arquitectura y entrenamiento

La model card describe un modelo de lenguaje de aproximadamente 1 millón de parámetros entrenado "desde nada" en menos de un minuto sobre una GPU gratuita de Colab. No se especifican el número de capas, la dimensión del modelo, el número de cabezas de atención, la longitud de contexto ni el tokenizador empleado. Por el tamaño y el caso de uso, se trata con toda probabilidad de un transformer decoder-only de pocas capas, pero este dato no está confirmado en la información disponible.

Los datos de entrenamiento consisten en el fichero `tricks.jsonl`, que contiene las siete habilidades con aproximadamente una docena de formas de pedir cada una. No se documenta el número de tokens de entrenamiento, la composición del dataset más allá de ese fichero, ni si hubo ajuste por RLHF o DPO. La innovación técnica destacable no está en el modelo en sí, sino en la cadena de despliegue: el modelo genera un programa corto que el firmware del ESP32-S3 ejecuta, y el chip lee únicamente ASCII, por lo que las diacríticas del checo se eliminan antes de la inferencia.

## Capacidades

- Traducción de frases cortas en checo a programas de control de hardware ("tricks").
- Lectura de sensor de humedad y generación de respuestas como "zalij me!" o "mam se fajn".
- Activación de zumbador con secuencias de tres notas.
- Control de servo para gestos de saludo.
- Control de iluminación LED (encendido verde, apagado).
- Lectura y escritura de temperatura.
- Rechazo explícito de peticiones fuera de dominio ("to neumim").
- Generalización limitada a frases no vistas: acierta algunas variantes y falla otras.
- No dispone de tool calling, function calling, razonamiento multi-paso, visión, audio ni modo thinking.
- Capacidad multilingüe nula: solo checo, y en el chip solo ASCII.

## Casos de uso

- Docencia de IA embebida: servir como ejemplo completo de la lección 6 del curso "AI in your hand", desde la recolección de datos hasta el flasheo del firmware, para que los alumnos reproduzcan el pipeline en una GPU gratuita de Colab.
- Robot de planta de interior: montar el modelo en un ESP32-S3 con sensor SHT40, servo, zumbador y pantalla para que la planta "pida" agua, cante, salude o se ilumine según la frase que reciba.
- Prototipado de interfaces de voz o texto de bajo coste: usar el patrón de "frase corta a programa" para validar interacciones por comandos en dispositivos sin conectividad.
- Demostración de inferencia on-device: mostrar en charlas o talleres que un modelo de 1M de parámetros cabe y corre en un microcontrolador, sin servidor ni nube, con el runtime esp32-ai.
- Base para experimentos de destilación de intenciones: ampliar `tricks.jsonl` con más formas de pedir cada habilidad y reentrenar en menos de un minuto para medir cómo mejora la generalización a frases no vistas.
- Ejercicio de evaluación de robustez lingüística: estudiar el efecto de eliminar diacríticas y de limitar el vocabulario en la precisión de un modelo minúsculo.
- Punto de partida para otros robots etiquetados `ai-in-your-hand`: reutilizar el formato de datos y el flujo de despliegue para crear variantes con otras habilidades y hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas cuantitativas de precisión, latencia ni throughput; solo indica cualitativamente que el modelo "acierta algunas frases que nunca vio y falla otras".

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el destino; el modelo corre en el ESP32-S3, no en GPU. Para reentrenar, la model card indica que basta una GPU gratuita de Colab y menos de un minuto de cómputo.
- Hardware de destino: ESP32-S3 con sensor SHT40, servo, zumbador y pantalla, según los pines y componentes de Franta descritos en el repositorio esp32-robot.
- GPU recomendadas: no disponible; el entrenamiento documentado usa Colab gratuito, sin especificar el modelo de GPU.
- Cabe en GPU de consumo: sí para entrenamiento, dado el tamaño de 1M de parámetros; para inferencia el destino es el microcontrolador.
- Opciones de despliegue: runtime slvDev/esp32-ai (MIT), copiando los ficheros a `robots/kytka/model` y ejecutando `MODEL=robots/kytka/model ./flash.sh`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (modelos de lenguaje de aproximadamente 1M de parámetros para ESP32-S3 con la misma tarea de traducción de intenciones a programas).

## Limitaciones y advertencias

- Dominio cerrado: solo cubre siete habilidades y no responde a peticiones generales; fuera de dominio devuelve "to neumim".
- Generalización frágil: con una docena de formas por habilidad, falla en frases no vistas; la propia model card recomienda añadir más ejemplos y reentrenar.
- Idioma único: solo checo, y en el chip se eliminan las diacríticas porque el dispositivo lee ASCII, lo que puede degradar la interpretación de frases ambiguas.
- Tamaño mínimo: 1M de parámetros implica capacidad lingüística muy limitada y alta sensibilidad a variaciones de formulación.
- Riesgo de alucinación: no documentado con métricas; en un modelo de este tamaño, la generación de programas inválidos o de acciones no previstas es un riesgo real en producción.
- Sesgos: no documentados.
- Licencia MIT: permite uso comercial y modificación, pero el modelo se distribuye sin garantías y la responsabilidad del despliegue recae en el integrador.
- Dependencia de hardware y firmware concretos: el flujo de despliegue está atado al repositorio esp32-robot y a los pines de Franta; cambios de placa requieren adaptar el firmware.
- Repositorio vacío en Hugging Face: tamaño de 0.0 GB y cero descargas, por lo que los pesos podrían no estar publicados en el hub; conviene verificar los repositorios de GitHub antes de intentar el despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Unt1l1f1nd/kytka-esp32
- Curso "AI in your hand", lección 6: https://moudrkat.github.io/ai-in-your-hand/
- Repositorio del robot ESP32: https://github.com/moudrkat/esp32-robot
- Runtime esp32-ai (slvDev, MIT): https://github.com/slvDev/esp32-ai
