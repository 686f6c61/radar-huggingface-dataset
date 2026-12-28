# semfence/pingo-ptbr-edge

## Resumen

Pingo pt-BR edge es un modelo de síntesis de voz (text-to-speech) en portugués de Brasil desarrollado por SemFence, entrenado desde cero y diseñado específicamente para ejecutarse en microcontroladores y dispositivos de borde (edge). Con solo 199.318 parámetros (148 KiB de pesos), el modelo convierte texto plano en audio a 24 kHz en C puro, sin bibliotecas externas y sin diccionario de pronunciación: lee las letras directamente.

Su relevancia radica en la eficiencia extrema: cabe en un ESP32 común sin PSRAM, donde sintetiza a 1,74× el tiempo real leyendo los pesos desde la flash (y 4,03× si se copian a RAM), y en un único núcleo de Ryzen 5 5600GT alcanza entre 787× y 922× el tiempo real, con un primer sonido en 0,4 ms. El streaming entrega audio en bloques de 10 ms, lo que lo hace apto para aplicaciones embebidas en tiempo real.

La licencia CC-BY-NC-4.0 restringe el uso comercial, que requiere autorización por escrito de SemFence. El modelo se distribuye como paquete Python con pesos embebidos y como firmware C para ESP32, con demo en navegador mediante WebAssembly.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de dos etapas: lector (6 convoluciones + 2 capas de atención con ventana de 64 cuadros) + vocoder (predicción de envolventes a 10 ms con síntesis aditiva de armónicos y ruido moldeado) |
| Parametros totales | 199.318 (lector: 117.329 en 4 bits; vocoder: 81.989 en 8 bits) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Atención con ventana de 64 cuadros (640 ms de historial) en la etapa de lector |
| Tipos de cuantizacion | Pesos cuantizados a 4 bits (lector) y 8 bits (vocoder); 148 KiB de pesos totales |
| Idiomas soportados | Portugués de Brasil (pt-BR) |
| Licencia | CC-BY-NC-4.0 (uso no comercial; comercial requiere autorización escrita) |
| Formato de pesos | safetensors (según metadatos del Hub); pesos embebidos en librería Python y firmware C |

## Arquitectura y entrenamiento

El pipeline tiene tres fases: normalización de texto mediante reglas (sin diccionario ni fonemas), un lector que convierte letras en 24 características de habla más 24 señales libres cada 10 ms, y un vocoder que transforma esas representaciones en audio. El lector, de 117.329 parámetros en 4 bits, usa seis convoluciones para procesar las letras, una rama pequeña para decidir la duración de cada letra y dos capas de atención que miran 64 cuadros atrás para producir las características. El diseño sigue a PiVo-1.4M, aproximadamente diez veces más pequeño.

El vocoder, de 81.989 parámetros en 8 bits, no genera muestras de audio de forma directa: cada 10 ms predice envolventes y una síntesis de cuentas fijas genera los armónicos de la voz hasta 8 kHz y ruido moldeado hasta 12 kHz. Las 24 señales libres se combinan entre lector y vocoder durante el entrenamiento. El modelo se entrenó desde cero en menos de 3 horas en una RTX 4070, sumando todas las etapas, sobre los datasets `semfence/ptbr-synthetic-speech` y `semfence/ptbr-sentences`. No se ha publicado información sobre RLHF, DPO u otras etapas de alineación.

## Capacidades

- Síntesis de voz en portugués de Brasil a 24 kHz, mono, en streaming con bloques de 10 ms.
- Dos voces seleccionables: `female` (por defecto) y `male`.
- Normalización automática de texto: números, fechas, horas, valores en reales (R$), porcentajes, ordinales, abreviaturas y siglas.
- Pronunciación sin diccionario: el modelo lee las letras directamente.
- Ejecución en C puro sin dependencias externas y sin descargas en tiempo de inferencia.
- Despliegue en ESP32 (firmware completo de 354 KB con modelo y lectura de texto).
- Despliegue en navegador mediante WebAssembly.
- API Python (`pingo_ptbr`) con métodos `save()` y `stream()`.
- No dispone de tool calling, capacidades de agente, razonamiento multi-paso, visión ni audio de entrada.

## Casos de uso

- Avisos en electrodomésticos y dispositivos del hogar: un ESP32 integrado en un temporizador, termostato o sistema de alarma puede anunciar estados como "Batería en 15%" o "El portón del garaje sigue abierto" sin conexión a la nube, gracias a que el firmware completo ocupa 354 KB y sintetiza más rápido que el tiempo real.
- Sistemas de megafonía embebida: paneles informativos en transporte público o comercios pueden leer números de línea, horarios y tarifas en portugués con la normalización integrada de fechas, horas y valores monetarios.
- Interfaces de accesibilidad en dispositivos sin pantalla: lectores de texto para personas con discapacidad visual en equipos de bajo coste, aprovechando la síntesis en tiempo real con latencia de primer sonido de 0,4 ms.
- Prototipado rápido de experiencias de voz en web: la demo en WebAssembly permite probar la voz en el navegador sin instalación, útil para validar guiones y flujos antes de portar a hardware.
- Juguetes y dispositivos educativos infantiles: la voz femenina y masculina combinadas con coste mínimo de hardware (ESP32 sin PSRAM) permiten incorporar habla en productos de bajo margen.
- Anuncios de estado en automatización industrial y domótica: mensajes generados localmente a partir de telemetría ("temperatura de 21,5 grados", "batería al 15%") sin depender de servicios de TTS en la nube, lo que reduce latencia y dependencias de conectividad.
- Integración en pipelines de audio en CPU: la velocidad de 787-922× el tiempo real en un núcleo de Ryzen permite pregenerar grandes lotes de audio para guiones, tests o contenidos en portugués sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento publicados por el autor son de velocidad de inferencia:

| Entorno | Velocidad | Notas |
|---|---|---|
| ESP32 a 240 MHz, sin PSRAM (pesos en flash) | 1,74× tiempo real | Firmware completo: 354 KB |
| ESP32 a 240 MHz, sin PSRAM (pesos en RAM) | 4,03× tiempo real | — |
| Un núcleo de Ryzen 5 5600GT | 787-922× tiempo real | Primer sonido en 0,4 ms |

## Requisitos de hardware

- VRAM para inferencia: no requiere GPU; el modelo pesa 148 KiB en pesos cuantizados y funciona íntegramente en CPU.
- GPU recomendadas: no son necesarias. El entrenamiento completo se realizó en una RTX 4070 en menos de 3 horas.
- Dispositivos compatibles: ESP32 común a 240 MHz sin PSRAM (1,74× tiempo real con pesos en flash, 4,03× en RAM); cualquier CPU de escritorio o portátil moderno.
- Despliegue: librería Python `pingo_ptbr` (requiere compilador C; NumPy opcional), código C con `make` (`./say` y `./bench`), firmware ESP32 con ESP-IDF 5.5, y WebAssembly para navegador.
- Latencia y throughput: primer sonido a 0,4 ms en Ryzen 5 5600GT; streaming en bloques de 10 ms (hasta 240 muestras por callback en C).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pingo pt-BR edge | 199.318 | Atención de 64 cuadros (640 ms) | pt-BR | CC-BY-NC-4.0 | Hugging Face, firmware ESP32, WebAssembly |
| PiVo-1.4M (referencia de diseño) | ~1,4 M (aprox., según nombre) | No disponible | No disponible | No disponible | Hugging Face |
| Pingo en edge (pingo-en-edge) | No disponible | No disponible | Inglés | No disponible | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar rendimiento de calidad de voz frente a alternativas; la comparación se limita a tamaño, licencia y disponibilidad.

## Limitaciones y advertencias

- Licencia CC-BY-NC-4.0: el uso comercial está prohibido sin autorización por escrito de SemFence; cualquier despliegue en producto o servicio comercial requiere contacto previo.
- Solo soporta portugués de Brasil; no hay soporte multilingüe.
- El modelo lee letras sin diccionario, por lo que la calidad de pronunciación de palabras irregulares o extranjerismos depende de las reglas de normalización y puede ser imperfecta.
- Solo dos voces disponibles (`female` y `male`); no hay control de estilo ni de emoción documentado.
- La ventana de atención del lector es de 64 cuadros (640 ms), lo que condiciona la prosodia en frases largas.
- No se han publicado evaluaciones objetivas de calidad (MOS u otras), sesgos o tasas de error de pronunciación.
- El firmware de ESP32 se ha probado con ESP-IDF 5.5; versiones distintas pueden requerir ajustes.
- Al ser un modelo entrenado sobre datasets sintéticos y de frases, la cobertura de vocabulario y contextos puede ser limitada fuera de los dominios representados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/semfence/pingo-ptbr-edge
- Modelo en inglés: https://huggingface.co/semfence/pingo-en-edge
- Demo en navegador: https://huggingface.co/spaces/semfence/pingo-ptbr-demo
- Demo en ESP32 vía USB: https://semfence.github.io/pingo-edge-ttgo/
- Repositorio WebAssembly: https://github.com/SemFence/pingo-ptbr-edge/tree/main/web
- Referencia de diseño PiVo-1.4M: https://huggingface.co/empero-ai/PiVo-1.4M
- Documentación de licencia de pesos: https://huggingface.co/semfence/pingo-ptbr-edge/blob/main/LICENSE-WEIGHTS.md
- Contacto del autor: https://semfence.com
- Documentación ESP-IDF 5.5: https://docs.espressif.com/projects/esp-idf/en/v5.5/esp32/get-started/
