# semfence/pingo-ptbr-edge

## Resumen
pingo-ptbr-edge es una edición de pingo-ptbr, un modelo text-to-speech para portugués brasileño desarrollado por semfence, rediseñado específicamente para su ejecución en microcontroladores como el ESP32-S3. El modelo completo ocupa 379.814 parámetros: un modelo acústico de 270.081 parámetros cuantizado a 4 bits (131 KiB) y un vocoder FARGAN reducido denominado xxs, con 109.733 parámetros en int8 (107 KiB) entrenado desde cero. El runtime principal está implementado en C puro (solo libm), sin dependencias de PyTorch ni necesidad de red, y coexiste con implementaciones en PyTorch, MLX, JavaScript y WebAssembly.

La relevancia del proyecto radica en su orientación a TinyML embebido: el vocoder xxs consume aproximadamente 39,6 MMAC/s frente a los ~299 MMAC/s del vocoder original del pingo-ptbr, una reducción de 7,4 veces en el coste computacional del vocoder. El autor reporta que el modelo ha llegado a ejecutarse en una TTGO T-Display V1 con ESP32 común (no S3) a 1,12 veces el tiempo real, con un WER del 0,81 % (voz F_s4) y 1,09 % (voz M_sm4) medido con MiniMax pt sobre 100 frases por voz transcritas con Whisper large-v3-turbo. Se trata de un modelo de nicho, con 0 descargas reportadas y 16 likes, cuya configuración MLX/PyTorch también permite experimentar en escritorio y navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Acústico (4 bits) + vocoder FARGAN reducido (xxs) |
| Parametros totales | 379.814 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (TTS); límite de 64 tokens sin PSRAM, 256 tokens con PSRAM; 104 tokens por fragmento en firmware TTGO |
| Tipos de cuantizacion | Acústico en 4 bits simétrico por fila (también 5, 6 y 8 bits); vocoder en int8 |
| Idiomas soportados | pt (portugués brasileño) |
| Licencia | cc-by-4.0 |
| Formato de pesos | C puro (libm), PyTorch, MLX, JavaScript, WebAssembly |

## Arquitectura y entrenamiento
El componente acústico conserva la arquitectura del pingo-ptbr original con 270.081 parámetros y se cuantiza de forma simétrica por fila a 4 bits (valores de −7 a 7 con escala float por fila, dos pesos por byte); solo los pesos bidimensionales se cuantizan, dejando los vectores en punto flotante. El vocoder xxs no se derivó recortando el vocoder FARGAN original de 816.597 parámetros (procedente del PiVo), sino que se entrenó desde cero con capas más estrechas (C=24, d1=32, d2=48, F=48, H1=48, H2=40, H3=40, S=40).

El entrenamiento del vocoder siguió la receta de Opus: pérdida STFT multirresolución más 0,03 × pérdida de coseno, optimizador AdamW, cuantización suave de 8 bits durante el entrenamiento, sobre 500.000 secuencias de audio sintético (el doble que la variante xs), durante 45 épocas (mejor resultado en la época 38), con una RTX 3090 alquilada durante 133 minutos (~0,5 USD). El autor advierte que el xxs está por delante del xs (0,2656 frente a 0,2814 de val_spect) habiendo usado el doble de datos, por lo que no se puede concluir que la arquitectura sea superior; la elección entre variantes se hizo por escucha subjetiva. También entrenó variantes intermedias: s (262 mil parámetros, 90 MMAC/s, val_spect 0,2487) y xs (160 mil parámetros, 56 MMAC/s, val_spect 0,2814).

## Capacidades
- Síntesis de voz en portugués brasileño como pipeline text-to-speech.
- Ejecución en microcontroladores (ESP32-S3, ESP32) con runtime en C puro y solo libm.
- Runtime alternativo en PyTorch y MLX para pruebas en escritorio.
- Implementaciones en JavaScript y WebAssembly para ejecución en navegador.
- Firmware para TTGO T-Display V1 con instalación por USB y generación de voz en placa (Chrome o Edge en el ordenador).
- Fonemizador ejecutado en el host; el microcontrolador recibe el texto ya fonemizado.
- Soporte de cuantización seleccionable del acústico (float, 8, 6, 5 y 4 bits) con muestras comparativas incluidas.
- Parámetro de velocidad de habla para compensar las variaciones de duración del acústico a 4 bits.

## Casos de uso
- Dispositivos embebidos con síntesis de voz local: integración en placas ESP32/ESP32-S3 para dar feedback oral a sistemas de domótica, sensores o electrodomésticos sin dependencia de red ni de servicios en la nube, gracias a que el runtime en C puro solo requiere libm.
- Juguetes e interfaz de voz de bajo coste: el modelo completo pesa 379.814 parámetros y el firmware ocupa 443–448 KB, lo que permite sostener la síntesis en flash y SRAM de placas de bajo coste y 4 MB de flash.
- Terminales de acceso o avisos en espacios públicos: mensajes fijos o plantillas en portugués brasileño con generación local, sin enviar texto a la nube, reduciendo dependencias y latencia de red.
- Aplicaciones de accesibilidad en dispositivos de gama muy baja: lectura en voz alta de avisos, estados o confirmaciones mediante un vocoder int8 (107 KiB) y un acústico de 4 bits (131 KiB).
- Investigación académica y prototipado TinyML: base de partida para experimentar con variantes s (90 MMAC/s) y xs (56 MMAC/s) documentadas en `training/sizes.py`, comparando calidad percibida frente a coste de cómputo en la placa.
- Demostraciones en navegador: las implementaciones en JavaScript y WebAssembly permiten probar la síntesis en el PC antes de desplegar en el microcontrolador, y la página de TTGO flashea el firmware por USB.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| WER (voz F_s4) | 0,81 % | MiniMax pt, 100 frases por voz, transcripción con Whisper large-v3-turbo, normalizador de open-tts-leaderboard |
| WER (voz M_sm4) | 1,09 % | Mismas condiciones |
| val_spect vocoder xxs (float) | 0,2656 | 110 mil parámetros, 38,7 MMAC/s |
| val_spect vocoder xxs (int8 simulado) | 0,2661 | 110 mil parámetros, 38,7 MMAC/s |
| val_spect vocoder s | 0,2487 | 262 mil parámetros, 90 MMAC/s |
| val_spect vocoder xs | 0,2814 | 160 mil parámetros, 56 MMAC/s |
| Tiempo real en TTGO T-Display V1 (firmware con MAC16) | 1,12× | 8 frases, 66,1 s de audio en 59,2 s |
| Tiempo real en TTGO T-Display V1 (C publicado) | 0,47× | Frase de prueba de 2,29 s |
| Latencia hasta primer audio | 0,2–0,5 s | En firmware MAC16, según longitud de la frase |
| Duración de habla a 4 bits | −2,2 % total | 12.286 frente a 12.560 cuadros; rango por frase de −7 % a +1 % |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible; los datos anteriores son medidas internas del autor.

## Requisitos de hardware
- Placa objetivo: ESP32-S3; el firmware compila para S3 pero el autor indica que todavía no se ha ejecutado en esa placa. Sí hay medidas sobre ESP32-D0WDQ6 a 240 MHz (TTGO T-Display V1, 4 MB de flash, sin PSRAM).
- Tamaño de firmware medido con `idf.py size`: 443 KB sin PSRAM y 448 KB con PSRAM; RAM interna fija 148 KB (sin PSRAM) o 151 KB (con PSRAM) de 342 KB totales.
- Distribución de memoria: pesos del vocoder en SRAM interna (releídos 400 veces por segundo), pesos del acústico en flash; el encoder consume aproximadamente 23 KB para 30 tokens y, con PSRAM, el límite de tokens sube de 64 a 256.
- Pico de RAM interna de trabajo estimado en ~50 KB para la frase de prueba (estimación no medida en la placa); ~95 KB libres durante la generación en la versión con MAC16.
- Limitación de fragmento: 104 tokens por trozo de texto en el firmware con MAC16 sobre TTGO.
- GPU: no aplica para el despliegue embebido. El entrenamiento del vocoder usó una RTX 3090.
- Despliegue alternativo: runtime PyTorch, MLX (lib mlx), JavaScript y WebAssembly; el repositorio no incluye opciones de vLLM, llama.cpp, Ollama o TGI (no son aplicables a un TTS).
- Throughput: ~1,12× tiempo real en ESP32 con MAC16; 0,47× con el código C publicado en este repositorio.

## Comparativa con modelos similares

| Modelo | Parametros totales | Vocoder / coste | Contexto de tokens | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pingo-ptbr-edge | 379.814 | FARGAN xxs, int8, ~39,6 MMAC/s | 64 sin PSRAM / 256 con PSRAM | cc-by-4.0 | Hugging Face (repo ~0,0 GB) |
| pingo-ptbr | 1.086.678 | FARGAN 816.597 par., ~299 MMAC/s | no disponible | cc-by-4.0 (según repo base) | Hugging Face |
| Variante s (en training/sizes.py) | 262 mil | 90 MMAC/s | no disponible | cc-by-4.0 | Incluida en el repo |
| Variante xs (en training/sizes.py) | 160 mil | 56 MMAC/s | no disponible | cc-by-4.0 | Incluida en el repo |

No se dispone de otros modelos TTS en portugués brasileño para microcontrolador en la información proporcionada; las comparaciones anteriores son con las variantes del propio proyecto.

## Limitaciones y advertencias
- Estado declarado por el autor: el 1,12× se midió con un firmware que acelera matrices (MAC16) cuyo código fuente no está publicado en el repositorio; con el código C aquí disponible la misma placa hace 0,47×. En ESP32-S3 el firmware compila pero aún no se ha ejecutado.
- Calidad subjetiva: la escucha la realizó el autor (una sola persona), no un panel de oyentes; describe el timbre como "llamada telefónica" y algo metálico.
- La cuantización a 4 bits acorta las duraciones previstas (−2,2 % en el total de 21 frases, hasta −7 % por frase; −8 % en la frase de prueba frente al acústico en 8 bits), lo que acelera el habla; se recomienda ajustar el parámetro de velocidad.
- val_spect no mide calidad percibida y las comparaciones entre variantes (xxs frente a xs) están confundidas por diferencias en el volumen de datos de entrenamiento.
- Idioma único: portugués brasileño; el fonemizador se ejecuta en el host, no en la placa.
- Riesgo de alucinación no aplica en sentido estricto a un TTS, pero la salida depende de la calidad del texto fonemizado y de los transitores; los resultados de WER se basan en un conjunto sintético (MiniMax pt) y un único transcriptor (Whisper large-v3-turbo).
- Sin benchmarks públicos independientes ni descargas registradas (0 descargas en el momento de la ficha); el modelo es experimental.
- Licencia CC-BY-4.0: permite uso comercial con atribución; el modelo original pingo-ptbr se distribuye bajo la misma licencia según el repositorio base.
- Restricciones de memoria: 104 tokens por fragmento en el firmware MAC16; sin PSRAM el encoder se limita a 64 tokens.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/semfence/pingo-ptbr-edge
- Modelo base pingo-ptbr: https://huggingface.co/semfence/pingo-ptbr
- Demo/firmware para TTGO: https://semfence.github.io/pingo-edge-ttgo/
- Datasets asociados: https://huggingface.co/datasets/semfence/ptbr-synthetic-speech y https://huggingface.co/datasets/semfence/ptbr-sentences
- Repositorio de código: no disponible
- Paper: no disponible
