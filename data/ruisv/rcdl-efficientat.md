# ruisv/rcdl-efficientat

## Resumen

EfficientAT mn10_as para RK3588 es un modelo de etiquetado de audio (audio tagging) compilado en formato `.rnpu` para la NPU de los SoC Rockchip RK3588 y RK3588S. Lo publica el autor ruisv como parte del ecosistema RCDL, una biblioteca en C++17 y Python orientada a visión y voz sobre estas placas. El modelo es una conversión del EfficientAT `mn10_as` de fschmid56, entrenado originalmente sobre AudioSet, que clasifica audio en las 527 clases de esa ontología (voz, música, animales, alarmas y un largo etcétera), cada una con una probabilidad independiente vía sigmoid.

La relevancia de esta ficha no está en el modelo en sí, sino en el formato y el stack: se distribuye ya compilado, listo para cargar sin PyTorch, sin exportación a ONNX y sin ejecutar el compilador en la placa. Un único grafo fp16 de 9,8 MB se ejecuta sobre la pila NPU propia de RCDL, que maneja directamente el driver del kernel rknpu, de modo que no requiere librknnrt ni rknn-toolkit2. Esto lo convierte en una pieza práctica para despliegues de audio en el borde sobre hardware Rockchip de bajo consumo.

El modelo resuelve un problema acotado pero útil: dado un fragmento de audio de 10 segundos a 16 o 32 kHz mono, devuelve 527 probabilidades de etiqueta. La latencia medida en placa es de unos 109-111 ms por clip completo, de los cuales solo 25-26 ms corresponden a la ejecución del modelo en la NPU; el resto es el front-end mel en CPU. La licencia MIT de los pesos y del código facilita su redistribución, incluso comercial, con la salvedad de la atribución CC BY-SA 4.0 de la ontología de AudioSet.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientAT mn10_as (red neuronal convolucional eficiente para audio), compilada a grafo fp16 `.rnpu` |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 10 s de audio por inferencia (ventana deslizante de 5 s para audios más largos) |
| Tipos de cuantizacion | fp16 (único formato distribuido) |
| Idiomas soportados | no aplica (clasificación de audio, no texto); etiquetas en inglés |
| Licencia | MIT (pesos y código); ontología de AudioSet CC BY-SA 4.0 |
| Formato de pesos | `.rnpu` (formato propietario de RCDL para NPU Rockchip) |
| Entrada | log-mel `[1,1,128,1000]` (10 s a 32 kHz) |
| Salida | `[1,527]` probabilidades sigmoid independientes |
| Tamano del artefacto | 9,8 MB (modelo) + < 0,1 MB (etiquetas CSV) |
| Hardware objetivo | Rockchip RK3588 / RK3588S (NPU) |
| Version minima de runtime | RCDL 0.3.1 |

## Arquitectura y entrenamiento

El modelo subyacente es EfficientAT `mn10_as`, una arquitectura convolucional diseñada para etiquetado de audio eficiente y entrenada sobre AudioSet. La información disponible no detalla la composición exacta del dataset, el número de tokens ni si hubo fases de ajuste fino adicionales; lo que sí se indica es que los pesos originales provienen de fschmid56 y que se distribuyen bajo licencia MIT. La conversión a `.rnpu` la realiza el compilador de RCDL a partir de un ONNX, generando un grafo fp16 que se ejecuta sobre la NPU del RK3588.

El front-end es parte relevante del pipeline y se ejecuta en CPU: remuestreo de 16 kHz a 32 kHz con sinc enventanado, pre-énfasis 0.97, STFT centrada (ventana 1024, Hann 800, hop 320), banco de filtros mel de Kaldi sobre 0-15 kHz y normalización `(log(x + 1e-5) + 4.5) / 5`. Según el autor, esta implementación se desvía menos de 2,2e-5 respecto a la original. No se documentan innovaciones de decodificación especulativa ni atención lineal; la aportación técnica está en el stack de compilación y ejecución sobre NPU, no en el modelo en sí.

## Capacidades

- Etiquetado de audio multietiqueta sobre las 527 clases de AudioSet, con probabilidades sigmoid independientes que no suman 1.
- Detección de voz, música, animales, alarmas, sonidos ambientales y ruido, entre otras categorías.
- Procesamiento de clips de hasta 10 s; audios más largos se segmentan en ventanas de 10 s con solape de 5 s, conservando la probabilidad máxima por clase.
- Entrada de audio mono a 16 kHz o 32 kHz, en formato int16 o float en [-1, 1]; otras frecuencias se rechazan.
- Ejecución sobre NPU RK3588/RK3588S con un único grafo fp16 y runtime propio de RCDL.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es un clasificador puro.
- No dispone de capacidades multilingües en el sentido de texto; las etiquetas de salida están en inglés.

## Casos de uso

- Monitorización acústica en el borde: desplegar el modelo en una placa RK3588 para detectar eventos sonoros (alarmas, cristales rotos, ladridos) en tiempo casi real, aprovechando los ~26 ms de inferencia en NPU y el bajo consumo del SoC.
- Indexado y búsqueda de archivos de audio: etiquetar automáticamente grabaciones largas en ventanas de 10 s para construir metadatos consultables por categoría (música, voz, ambiente).
- Moderación de contenido en plataformas de audio: filtrar clips que contengan categorías sensibles según umbrales por clase, dado que las probabilidades son independientes y permiten ajustar la sensibilidad.
- Asistentes de accesibilidad: clasificar sonidos del entorno (timbre, alarma, tráfico) y notificar a personas con discapacidad auditiva, con latencia inferior a 150 ms por clip.
- Analítica de medios y publicidad: estimar la composición sonora de emisiones o podcasts (proporción de voz frente a música, presencia de jingles) para informes automatizados.
- Detección de anomalías en entornos industriales: identificar sonidos anómalos en maquinaria comparando las probabilidades frente a umbrales calibrados por clase.
- Preprocesado para pipelines de voz: usar la etiqueta "Speech" como filtro previo antes de enviar audio a un sistema ASR, reduciendo coste en clips sin habla.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son mediciones de latencia y ejemplos cualitativos en placa, no benchmarks estándar (MMLU, etc., no aplican a un clasificador de audio).

| Metrica | RK3588S | RK3588 |
|---|---|---|
| Frase AISHELL-1 → 527 probabilidades | 111 ms | 109 ms |
| De los cuales, ejecución del modelo | 26,1 ms | 25,5 ms |
| Frase de voz: clase Speech | 0,81 | 0,81 |
| Tono de 1 kHz: clase Beep, bleep | 0,86 | 0,86 |
| Ruido blanco: clase Static | 0,47 | 0,47 |

Condiciones de medida: paquetes conda de RCDL 0.3.0, runtime NPU propio, un núcleo NPU, driver 0.9.8, kernel BSP 6.1.118 (RK3588S) y 6.1.141 (RK3588), governor `performance` y proceso fijado a los cuatro núcleos A76. Con `schedutil` por defecto, tareas que alternan NPU y CPU midieron hasta cuatro veces más lentas. En el clip 1 de AISHELL-1, las probabilidades coinciden con el modelo float hasta 0,002.

No se han publicado resultados de benchmarks estándar (mAP en AudioSet u otros) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: Rockchip RK3588 o RK3588S con NPU; no se ejecuta en GPU convencional ni en CPU de propósito general mediante este artefacto.
- VRAM: no aplica; el modelo usa la NPU y memoria del sistema del SoC. El artefacto ocupa 9,8 MB.
- GPU recomendadas: no aplica (no hay soporte CUDA ni ROCm para este formato).
- Cabe en hardware de consumo: sí, en placas SBC con RK3588/RK3588S (por ejemplo, familia Orange Pi 5, Radxa Rock 5, entre otras basadas en ese SoC).
- Despliegue: runtime RCDL 0.3.1 o superior (paquetes conda para linux-aarch64); no requiere librknnrt ni rknn-toolkit2.
- Latencia: ~109-111 ms por clip de 10 s de extremo a extremo; ~25-26 ms de modelo en NPU.
- Throughput: no disponible de forma explícita; a partir de la latencia se puede estimar en torno a 9 clips/s de extremo a extremo en un solo núcleo NPU, aunque el dato no está publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| EfficientAT mn10_as (esta ficha, `.rnpu`) | no disponible | 10 s de audio, 527 clases | MIT (pesos), CC BY-SA 4.0 (etiquetas) | Hugging Face, formato NPU Rockchip |
| EfficientAT mn10_as original (PyTorch) | no disponible | 10 s de audio, 527 clases | MIT | GitHub de fschmid56 |
| Otros clasificadores AudioSet (p. ej. PANNs, AST) | no disponible en esta información | 10 s de audio, 527 clases | variable según modelo | Hugging Face / GitHub |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada; la diferencia principal de esta variante es el formato precompilado para NPU Rockchip y su integración con RCDL, no una mejora de precisión frente al modelo original.

## Limitaciones y advertencias

- Las probabilidades son independientes (sigmoid por clase); no suman 1 y varias clases pueden activarse a la vez. Requiere umbrales calibrados por clase.
- Cada inferencia cubre 10 s; clips más cortos se rellenan con silencio y los más largos se segmentan con solape de 5 s, lo que puede suavizar eventos breves.
- Solo acepta audio mono a 16 kHz o 32 kHz; otras frecuencias se rechazan y hay que remuestrear antes.
- El front-end mel en CPU domina la latencia (~75 % del tiempo total); con governor `schedutil` las tareas mixtas NPU/CPU pueden ser hasta cuatro veces más lentas.
- Dependencia de un runtime específico (RCDL 0.3.1+) y de hardware Rockchip RK3588/RK3588S; no es portable a otras plataformas sin recompilar.
- Riesgo de falsos positivos y negativos en clases poco representadas o con solapamiento acústico; no se han publicado métricas de precisión/recall por clase.
- Las etiquetas de AudioSet están en inglés y su ontología tiene licencia CC BY-SA 4.0, que debe mantenerse al redistribuir el CSV.
- Sesgos del dataset AudioSet (grabaciones de YouTube) pueden trasladarse a las predicciones; no hay análisis de sesgo publicado.
- Uso comercial permitido por la licencia MIT de los pesos, pero conviene revisar la atribución CC BY-SA 4.0 de las etiquetas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ruisv/rcdl-efficientat
- Repositorio RCDL: https://github.com/ruisv/rcdl
- Documentación del stack NPU de RCDL: https://github.com/ruisv/rcdl/blob/main/docs/OPEN_NPU.md
- Versión en chino del documento anterior: https://github.com/ruisv/rcdl/blob/main/docs/OPEN_NPU.zh.md
- Script de compilación de modelos: https://github.com/ruisv/rcdl/blob/main/scripts/fetch_models.sh
- Contrato de entrada de modelos: https://github.com/ruisv/rcdl/blob/main/docs/MODELS.md
- EfficientAT upstream: https://github.com/fschmid56/EfficientAT
