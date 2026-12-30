# NikitHamal/sakhiya-laya-en

## Resumen

Sakhiya Laya EN es un modelo compacto de síntesis de voz (text-to-speech) en ingles desarrollado por Nikit Hamal dentro del proyecto Sakhiya. Con apenas 4,5 millones de parametros, emplea una arquitectura neuronal encoder-decoder acoplada a un sintetizador acustico ligero de tipo source-filter denominado LayaSF, que genera audio mono a 24 kHz directamente en CPU. Los pesos se distribuyen en formato ONNX cuantizado a INT8 (5,18 MB) y en un paquete GGUF con cuantizacion Q8_0 (4,84 MB), lo que lo convierte en una de las opciones mas ligeras disponibles para sintesis de voz en navegador o en entornos con recursos muy limitados.

El modelo parte de los pesos de tiny-voca, proyecto de Muhammed Nazeem, y los adapta mediante entrenamiento adicional sobre voz sintetica generada por un modelo maestro. Su relevancia actual reside en que demuestra que es posible ofrecer TTS en ingles funcional en el navegador mediante ONNX Runtime o Web SDK sin necesidad de GPU, algo practico para aplicaciones web accesibles, prototipos y sistemas embebidos. La licencia Sakhiya Preview Model License v2.0 restringe el uso a fines no comerciales con atribucion obligatoria, lo que condiciona su adopcion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder neuronal + sintetizador acustico source-filter (LayaSF) |
| Parametros totales | 4,5 M (4.554.605 segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS sin ventana de contexto de texto) |
| Tipos de cuantizacion | INT8 (ONNX) y Q8_0 (GGUF) |
| Idiomas soportados | Ingles (en) |
| Licencia | Sakhiya Preview Model License v2.0 (uso no comercial) |
| Formato de pesos | ONNX (laya_enc.int8.onnx, laya_dec.int8.onnx) y GGUF (model.q8_0.gguf) |
| Frecuencia de muestreo | 24.000 Hz mono |
| Tamano de pesos | 5,18 MB (ONNX INT8) / 4,84 MB (GGUF Q8_0) |
| Libreria | ONNX |

## Arquitectura y entrenamiento

El modelo se estructura en dos modulos ONNX separados: `laya_enc.int8.onnx` (2,04 MB), que actua como encoder de fonemas y prosodia, y `laya_dec.int8.onnx` (3,14 MB), que decodifica parametros acusticos. La salida del decoder alimenta LayaSF, un sintetizador source-filter implementado en DSP cuya configuracion (simbolos de fonemas y parametros de sintesis) se define en `config.json`. La implementacion de referencia del sintetizador se encuentra en `docs/laya_sf.js` dentro del repositorio del proyecto.

El entrenamiento arranco desde los pesos de tiny-voca (Apache 2.0) y continuo con datos de voz generada por un modelo maestro. No se especifican en la informacion disponible el numero de tokens o horas de audio empleadas, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o attention lineal.

## Capacidades

- Conversion de texto a voz en ingles a 24 kHz mono.
- Encodado de fonemas y prosodia, con decodificacion de parametros acusticos mediante un sintetizador source-filter ligero.
- Ejecucion en CPU sin GPU, tanto en navegador (Web SDK con ONNX Runtime) como en servidor (ONNX Runtime).
- Paquete GGUF Q8_0 para integracion en runtimes compatibles.
- Capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio de entrada o modo thinking: no disponibles (es un modelo puramente TTS).

## Casos de uso

- Locucion para aplicaciones web accesibles: el modelo puede cargarse desde el navegador con el SDK oficial (`sakhiya.js`) para leer contenido dinamico en voz alta sin enviar texto a servidores externos, gracias a sus 5 MB de pesos ONNX.
- Prototipos de interfaz conversacional: al ejecutarse en CPU y pesar menos de 6 MB, encaja en demo y pruebas de concepto de asistentes o chatbots donde no se justifica infraestructura de GPU.
- Sistemas embebidos y edge computing: despliegues en Raspberry Pi, dispositivos IoT o entornos con memoria limitada donde un modelo TTS de 4,5 M de parametros cabe en una fraccion minima de RAM.
- Documentacion tecnica locutada: generacion de narraciones en ingles para tutoriales, changelogs o guias de producto a partir de texto, integralles en pipelines de CI/CD.
- Aplicaciones educativas de idiomas: lectura de frases y ejercicios en ingles a 24 kHz para practicas de pronunciacion y comprension auditiva en entornos offline.
- Alertas y notificaciones en kioscos o terminales: avisos de voz producidos localmente en CPU sin conectividad, aprovechando que el modelo no requiere descarga de pesos grandes ni servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Tampoco se documentan metricas de latencia, throughput ni evaluaciones MOS (Mean Opinion Score) para este modelo.

## Requisitos de hardware

- VRAM estimada: 0 GB, ya que los pesos suman aproximadamente 5 MB (ONNX INT8) o 4,84 MB (GGUF Q8_0) y estan disenados para ejecucion en CPU.
- GPU recomendadas: no necesaria; no se especifican GPU compatibles porque la inferencia documentada es en CPU.
- Compatibilidad con GPU de consumo: innecesaria; el modelo cabe en cualquier dispositivo con unos pocos MB de RAM.
- Opciones de despliegue: ONNX Runtime en servidor, Web SDK en navegador (`sakhiya.js`), y runtime compatible con GGUF para el paquete `model.q8_0.gguf`. Consulte `INTEGRATION.md` en el repositorio para instrucciones concretas.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sakhiya Laya EN | 4,5 M | Ingles | ONNX INT8, GGUF Q8_0 | Sakhiya Preview Model License v2.0 (no comercial) | Hugging Face y SDK web |
| tiny-voca | no disponible | Ingles | no disponible | Apache 2.0 | GitHub (n4ze3m/tiny-voca) |

No se dispone de datos de otros modelos TTS comparables de tamano equivalente en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: la Sakhiya Preview Model License v2.0 permite solo uso no comercial (personal, educativo e investigacion) con atribucion obligatoria ("Voice by Sakhiya" + enlace al repositorio). Prohibida la redistribucion de pesos modificados, el entrenamiento de otros modelos de voz con sus salidas o pesos, y la suplantacion de identidad.
- Idioma unico: solo soporta ingles, sin capacidades multilingues.
- Modelo muy pequeno (4,5 M de parametros): cabe esperar una naturalidad, expresividad y cobertura prosodica inferior a la de modelos TTS de mayor tamano; no se publican evaluaciones objetivas que lo cuantifiquen.
- Riesgo de alucinacion o artefactos acusticos: al tratarse de un sintetizador source-filter entrenado con voz generada por un maestro, no se documenta su comportamiento ante entradas fuera de dominio, caracteres especiales o texto muy largo.
- Sin datos de entrenamiento publicados: se desconoce la composicion del dataset (voces, acentos, dominios), lo que impide evaluar sesgos de acento o estilo.
- Integracion acoplada al sintetizador: la salida del decoder requiere el sintetizador LayaSF y la tabla de fonemas de `config.json`; no es un TTS autonomo en el sentido de generar audio directo.
- Sin benchmarks publicados: no existe evidencia cuantitativa publicada de calidad subjetiva (MOS), latencia o robustez.
- Uso comercial no permitido: cualquier producto comercial requeriria negociar una licencia alternativa con el autor.

## Enlaces

- Hugging Face: https://huggingface.co/NikitHamal/sakhiya-laya-en
- Repositorio GitHub: https://github.com/NikitHamal/Sakhiya
- Demo en vivo: https://nikithamal.github.io/Sakhiya/
- Licencia de pesos: https://github.com/NikitHamal/Sakhiya/blob/main/LICENSE-MODELS.md
- Guia de integracion: https://github.com/NikitHamal/Sakhiya/blob/main/INTEGRATION.md
- Proyecto base tiny-voca: https://github.com/n4ze3m/tiny-voca
