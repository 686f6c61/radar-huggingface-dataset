# Xylolabs/gemma-4-26B-A4B-it-tt-model

## Resumen

`Xylolabs/gemma-4-26B-A4B-it-tt-model` es un paquete de despliegue (bundle) para hardware Tenstorrent Blackhole que sirve el modelo `google/gemma-4-26B-A4B-it` en su ruta de texto. No se trata de un modelo entrenado desde cero, sino de una redistribución optimizada del modelo base de Google, empaquetada por Xylolabs con pesos cuantizados en formato bfp4 (block floating point de 4 bits) y kernels específicos del acelerador Tensix.

El interés de este artefacto radica en que permite ejecutar un modelo Mixture-of-Experts de 26B parámetros totales y 4B parámetros activos sobre una única tarjeta Blackhole, un acelerador de IA de Tenstorrent orientado a inferencia de bajo consumo. El paquete se integra con el ecosistema `tt-model-manager` (`tt-model`) y expone un servidor compatible con la API de chat de OpenAI en el puerto 20000.

La licencia declarada es Apache-2.0, tanto para el código del bundle como para los pesos. El repositorio tiene 0 descargas y 0 likes, y fue creado el 20 de diciembre de 2026, por lo que se trata de un artefacto reciente y de nicho, orientado exclusivamente a usuarios con hardware Tenstorrent Blackhole en Linux x86-64.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (derivada de google/gemma-4-26B-A4B-it) |
| Parametros totales | 26B (segun el nombre del modelo base) |
| Parametros activos | 4B (segun el nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfp4 (block floating point de 4 bits, empaquetado) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (codigo del bundle y pesos) |
| Formato de pesos | Pesos bfp4 empaquetados en el repo `Xylolabs/gemma-4-26B-A4B-it-Tenstorrent-Tensix`, directorio `bfp4-packed/` |

## Arquitectura y entrenamiento

El modelo subyacente es `google/gemma-4-26B-A4B-it`, un transformer con arquitectura Mixture-of-Experts de 26B parámetros totales y 4B activos por token. Esta ficha no dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicó RLHF, DPO u otras técnicas de alineación; el bundle de Xylolabs no documenta nada de ello.

La contribución técnica de este artefacto es la cuantización a bfp4 y el empaquetado para Tenstorrent Blackhole. El servidor arranca las capas de expertos antes de que el endpoint de salud devuelva OK, y la ejecución se apoya en `tensix-runner` y `tensix-kernels`, proyectos de Xylolabs. El entorno requiere TT-NN 0.83.0 y SFPI 7.96.0, instalados mediante `install.sh`. No se documentan innovaciones de decodificación especulativa ni mecanismos de atención lineal en la información disponible.

## Capacidades

- Generación de texto en modo chat, con mensajes de texto enviados al endpoint compatible con la API de chat de OpenAI.
- Razonamiento y matemáticas básicas: el propio quickstart propone la consulta `What is 17 * 24?` como comprobación.
- Soporte de tool calling: el comando `tt-model check --no-tools` implica que existe una ruta con herramientas, aunque la model card no detalla el formato.
- Ejecución de un MoE de 26B parámetros totales con solo 4B activos, lo que reduce el coste computacional por token.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local sobre acelerador Tenstorrent Blackhole: el caso principal del paquete es servir `gemma-4-26B-A4B-it` en una única tarjeta Blackhole mediante `tt-model serve`, evitando GPUs de NVIDIA y reduciendo el consumo energético en despliegues de borde o en servidores con presupuesto térmico limitado.
- Prototipado de aplicaciones de chat con API compatible con OpenAI: el servidor expone `/v1/models` y mensajes de chat de texto, por lo que un cliente existente puede apuntar al puerto 20000 sin cambios en el código de integración.
- Validación de cuantización bfp4 en producción: investigadores que quieran medir la degradación de calidad de un MoE de 26B/4B al pasar a 4 bits en block floating point pueden usar este bundle como referencia reproducible frente al modelo original en BF16.
- Evaluación de la pila de software Tenstorrent: el paquete fija versiones concretas (TT-NN 0.83.0, SFPI 7.96.0) y commits concretos de `tensix-runner` y `tensix-kernels`, lo que lo convierte en un entorno controlado para reproducir benchmarks de la plataforma.
- Automatización de consultas aritméticas y de razonamiento corto: la comprobación `tt-model check --no-tools "What is 17 * 24?"` sirve como smoke test en pipelines de CI que verifican que el hardware y el servidor están operativos.
- Despliegue en entornos con requisitos de licencia permisiva: al ser Apache-2.0 tanto el código como los pesos, el bundle puede integrarse en productos comerciales sin las restricciones de uso de la licencia Gemma original, según lo declarado en la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Acelerador: una única tarjeta Tenstorrent Blackhole (un chip sirve la ruta de texto completa).
- Sistema operativo y CPU: Linux x86-64.
- Software: TT-NN 0.83.0 y SFPI 7.96.0, instalados por `install.sh` del repositorio `tt-model-manager`.
- VRAM: no aplica en el sentido habitual; los pesos bfp4 residen en la memoria del chip Blackhole. No se especifica la huella exacta en memoria.
- GPU de consumo (RTX 4090, etc.): no soportadas por este bundle; está empaquetado exclusivamente para Tensix/Blackhole.
- Opciones de despliegue: `tt-model pull` y `tt-model serve` (puerto 20000). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-26B-A4B-it-tt-model | 26B totales / 4B activos | no disponible | Tenstorrent Blackhole | Apache-2.0 | Bundle bfp4 en HF |
| google/gemma-4-26B-A4B-it | 26B totales / 4B activos | no disponible | GPU (BF16) | Licencia Gemma (segun el modelo base) | Modelo original en HF |
| Xylolabs/gemma-4-26B-A4B-it-Tenstorrent-Tensix | 26B totales / 4B activos | no disponible | Tenstorrent Blackhole | Apache-2.0 | Repo de pesos bfp4 en HF |

La comparativa se limita a las variantes del mismo modelo base, ya que la información disponible no incluye modelos de terceros comparables en rendimiento ni benchmarks que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Dependencia de hardware propietario: solo funciona en Tenstorrent Blackhole con Linux x86-64; no es portable a GPUs convencionales.
- Cuantización bfp4: la precisión de 4 bits puede degradar el rendimiento en tareas sensibles a la precisión numérica; no se publican métricas de calidad que lo cuantifiquen.
- Sin datos de benchmarks ni de evaluación: no hay evidencia publicada del rendimiento real del bundle frente al modelo original.
- Idiomas y contexto no documentados: no se especifica la ventana de contexto efectiva ni la cobertura lingüística.
- Licencia: la model card declara Apache-2.0 para pesos y código, pero el modelo base de Google puede estar sujeto a su propia licencia Gemma; conviene verificar la compatibilidad antes de uso comercial.
- Estado del repositorio: 0 descargas y 0 likes, creado en diciembre de 2026; es un artefacto muy reciente y sin validación comunitaria.
- Arranque lento: el servidor carga las capas de expertos antes de responder al health check, lo que puede retrasar la disponibilidad en despliegues automatizados.
- Marcas registradas: el proyecto es una iniciativa comunitaria independiente, no afiliada a Tenstorrent Inc.
- Riesgo de alucinación: no se documenta ninguna evaluación de fidelidad; aplican los riesgos habituales de un modelo de lenguaje generativo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-tt-model
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Pesos bfp4 empaquetados: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-Tenstorrent-Tensix/tree/bb575287f6e4009c0757864b522f706cb779e803/bfp4-packed
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/eabf478dc37db5707bebb437646cad58eba2d7b6
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels/tree/be7b4e29f02362d2dd1900a6bf79036f4742c750
- tensix-bfp-gptq (assets): https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
