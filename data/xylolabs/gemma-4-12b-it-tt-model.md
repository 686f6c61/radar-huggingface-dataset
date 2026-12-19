# Xylolabs/gemma-4-12B-it-tt-model

## Resumen

Xylolabs/gemma-4-12B-it-tt-model es un paquete de despliegue (bundle) para ejecutar el modelo google/gemma-4-12B-it sobre aceleradores Tenstorrent Blackhole, concretamente en las placas P150 (un chip) y P300 (dos chips en tensor paralelo TP2). No es un modelo entrenado desde cero: es una integración de inferencia que carga los pesos cuantizados en bfp4 desde Xylolabs/gemma-4-12B-it-Tenstorrent-Tensix y los sirve mediante un servidor HTTP compatible con la API de OpenAI, construido sobre tensix-runner, tensix-kernels y ttnn 0.83.0.

El interés de esta ficha radica en que documenta una alternativa de hardware no NVIDIA para servir un modelo denso de 12B parámetros con cuantización de 4 bits empaquetada, orientada a entornos de borde y estaciones de trabajo con TT-QuietBox 2. Las cifras publicadas por el autor indican 44,48 tokens/s de decodificación en P150 y 59,03 tokens/s en P300 con batch 1, con un consumo de 73,3 W y 121,0 W respectivamente.

La relevancia actual es doble: por un lado, amplía el ecosistema de inferencia más allá de CUDA; por otro, muestra un caso real de cuantización bfp4 (block floating point de 4 bits) aplicada a un modelo de la familia Gemma 4. El paquete está pensado para un único usuario y texto únicamente, con un contexto por defecto de 4.352 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base google/gemma-4-12B-it); inferencia sobre Tenstorrent Blackhole con tensix-runner y tensix-kernels |
| Parametros totales | 12B (según el nombre del modelo base; no se detalla desglose en la información disponible) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.352 tokens por defecto en este bundle (contexto máximo del modelo base: no disponible) |
| Tipos de cuantizacion | bfp4 empaquetado (bfp4-packed) para pesos en dispositivo |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (scripts y servidor del bundle; los pesos conservan la licencia upstream apache-2.0) |
| Formato de pesos | Pesos cargados desde Xylolabs/gemma-4-12B-it-Tenstorrent-Tensix (revisión 64fc328c87c6); formato exacto de fichero no disponible |
| Hardware objetivo | Tenstorrent Blackhole P150 (1 chip) y P300 (2 chips, TP2); TT-QuietBox 2 (p300c, 125 W TDP por chip) |
| Software requerido | Linux x86_64, TT-KMD >= 2.11, ttnn 0.83.0, SFPI 7.96.0, tt-model-manager |
| Interfaz de servicio | Servidor HTTP compatible con OpenAI en el puerto 20000 |
| Modo de decodificación | Decodificación greedy en dispositivo por defecto; MTP desactivado en las mediciones publicadas |
| Batch máximo | 1 (max_num_seqs: 1) |

## Arquitectura y entrenamiento

El modelo subyacente es google/gemma-4-12B-it, un transformer denso de 12.000 millones de parámetros de la familia Gemma 4 en su variante instruction-tuned. Esta ficha no aporta información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base; esos datos corresponden a la documentación de Google y no están disponibles en la información proporcionada.

La contribución técnica de este repositorio es la capa de ejecución en hardware Tenstorrent. Los pesos se almacenan en bfp4 empaquetado, una representación de punto flotante en bloque de 4 bits que reduce la huella de memoria y el ancho de banda necesario en los Tensix cores. La inferencia se ejecuta con tensix-runner y tensix-kernels sobre ttnn 0.83.0, con decodificación trazada (plain traced decode) y sin decodificación especulativa multi-token (MTP off). El primer arranque compila los kernels TT-NN en la caché del bundle, y cada longitud de prompt nueva se compila una vez y queda cacheada. El despliegue en dos chips usa tensor paralelo (TP2) para repartir los pesos y aumentar el throughput.

## Capacidades

- Generación de texto en inglés y otros idiomas del modelo base (lista de idiomas no disponible en esta información).
- Razonamiento y respuesta a instrucciones, heredados del modelo base instruction-tuned.
- Soporte de tool calling / function calling: el propio README incluye la comprobación `tt-model check --tools`.
- Integración con clientes compatibles con la API de OpenAI mediante el servidor HTTP del bundle.
- Ejecución en un chip (P150) o en dos chips en tensor paralelo (P300).
- Decodificación greedy determinista en dispositivo por defecto.
- Capacidades multimodales (visión, audio): no habilitadas en este bundle; el servicio es solo texto.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Asistente local en estación de trabajo con TT-QuietBox 2: el bundle expone un endpoint compatible con OpenAI en el puerto 20000, de modo que herramientas existentes (clientes de chat, SDK de OpenAI) pueden apuntar a `http://localhost:20000` sin cambios de código, con un consumo de 121 W en configuración P300.
- Prototipado de agentes con tool calling: la comprobación `tt-model check --tools` valida el soporte de llamadas a funciones, lo que permite conectar el modelo a herramientas locales en flujos de un solo usuario y contexto de 4.352 tokens.
- Evaluación de hardware alternativo a GPU: investigadores que comparan latencia y eficiencia energética entre aceleradores pueden usar las métricas publicadas (1,605 J/token en P150 y 2,050 J/token en P300) como referencia reproducible con ttnn 0.83.0.
- Generación de código asistida en entornos aislados: al ejecutarse en hardware local sin dependencia de CUDA ni de servicios en la nube, es adecuado para entornos con requisitos de soberanía de datos, siempre que las tareas quepan en 4.352 tokens de contexto.
- Servicio de resumen y extracción de información sobre documentos cortos: con batch 1 y contexto de 4.352 tokens, encaja en pipelines de procesamiento secuencial de fichas, correos o informes breves.
- Banco de pruebas para cuantización bfp4: el repositorio permite medir el impacto de la cuantización de 4 bits empaquetada frente a los pesos originales del modelo base en tareas de generación y tool calling.
- Demostraciones en ferias o entornos de borde: el bajo consumo (73,3 W en P150) y la ausencia de refrigeración de datacenter facilitan despliegues en cajas compactas como TT-QuietBox 2.

## Benchmarks y rendimiento

El autor publica métricas de rendimiento de inferencia (no de calidad de modelo). No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | Potencia (W) | J/token | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 206,7 | 2.476,6 | 44,48 | 73,3 | 1,605 | 1 chip, bfp4-packed (tg512: 45,70; d4096: 43,36) |
| p300 | 512 | 128 | 1 | 162,4 | 3.155,7 | 57,71 | 121,0 | 2,050 | 2 chips TP2, bfp4-packed (tg512: 59,03; d4096: 55,32) |

Condiciones de medida: Blackhole p300c (TT-QuietBox 2, 125 W TDP por chip), batch 1, decodificación trazada simple (MTP desactivado), ttnn 0.83.0, monitorización hwmon a 4 Hz. El README indica además 59,03 tokens/s de decodificación estable en P300 TP2.

## Requisitos de hardware

- Acelerador obligatorio: al menos un chip Tenstorrent Blackhole. Perfiles soportados: P150 (1 chip) y P300 (2 chips, TP2). También se referencia TT-QuietBox 2 (p300c, 125 W TDP por chip).
- VRAM: no aplica en el sentido habitual; los pesos bfp4 residen en la memoria del chip Blackhole. La memoria exacta por chip no está disponible en la información proporcionada.
- GPU NVIDIA: no soportadas por este bundle; el despliegue es específico de Tenstorrent.
- Sistema operativo y controladores: Linux x86_64, TT-KMD >= 2.11, SFPI 7.96.0 (se aprovisiona automáticamente en el venv del bundle si es necesario).
- Software de despliegue: tt-model-manager (`tt-model pull`, `tt-model serve`, `tt-model check`, `tt-model stop`), ttnn 0.83.0, tensix-runner y tensix-kernels. El servidor expone una API compatible con OpenAI.
- Latencia y throughput publicados: TTFT de 206,7 ms (P150) y 162,4 ms (P300) con ISL 512 y OSL 128; throughput de prompt de 2.476,6 tok/s (P150) y 3.155,7 tok/s (P300); generación de 44,48 tok/s (P150) y 57,71 tok/s (P300).
- Consumo: 73,3 W en P150 y 121,0 W en P300 en las condiciones de medida.
- Primer arranque: compila kernels TT-NN en la caché del bundle; las longitudes de prompt nuevas se compilan una vez.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Hardware | Throughput (tg) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs/gemma-4-12B-it-tt-model (P150) | 12B denso, bfp4 | 4.352 tokens (bundle) | 1 chip Blackhole | 44,48 tok/s | Apache-2.0 | Hugging Face, bundle para Tenstorrent |
| Xylolabs/gemma-4-12B-it-tt-model (P300) | 12B denso, bfp4 | 4.352 tokens (bundle) | 2 chips Blackhole (TP2) | 57,71 tok/s | Apache-2.0 | Hugging Face, bundle para Tenstorrent |
| google/gemma-4-12B-it | 12B denso | No disponible | GPU (no especificado en esta información) | No disponible | Apache-2.0 (según este bundle) | Hugging Face |
| Xylolabs/gemma-4-12B-it-Tenstorrent-Tensix | 12B denso, bfp4 | No disponible | Tenstorrent | No disponible | Apache-2.0 (upstream) | Hugging Face (repositorio de pesos) |

No se dispone de datos de rendimiento en GPU para el modelo base ni de otros bundles comparables en la información proporcionada, por lo que la comparación cuantitativa se limita a las dos configuraciones de hardware publicadas por el autor.

## Limitaciones y advertencias

- Solo texto: las entradas de imagen y audio no están habilitadas en este bundle, aunque el modelo base pueda soportarlas.
- Servicio de un solo usuario (`max_num_seqs: 1`); no es adecuado para cargas concurrentes.
- Contexto por defecto de 4.352 tokens, inferior al que puede soportar el modelo base; las tareas que excedan ese límite requerirán configuración adicional no documentada aquí.
- Decodificación greedy por defecto, lo que reduce la diversidad de las respuestas frente a muestreo.
- Dependencia estricta de hardware Tenstorrent Blackhole y de TT-KMD >= 2.11; no funciona en GPU NVIDIA ni en CPU.
- El primer arranque y cada longitud de prompt nueva implican compilación de kernels TT-NN, con la latencia inicial que ello conlleva.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; es un proyecto comunitario independiente, no afiliado a Tenstorrent Inc.
- Riesgo de alucinación inherente al modelo base: no se han publicado evaluaciones de calidad en esta información.
- Sesgos conocidos del modelo base: no documentados en la información proporcionada.
- Licencia Apache-2.0 en scripts y servidor; los pesos mantienen la licencia upstream apache-2.0 según el README. Verificar los términos de uso de Gemma 4 en la documentación oficial de Google antes de un despliegue comercial.
- Idiomas soportados no documentados en esta ficha; conviene validar el comportamiento multilingüe antes de usarlo en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-it-tt-model
- Pesos cuantizados: https://huggingface.co/Xylolabs/gemma-4-12B-it-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- tensix-runner (revisión referenciada): https://github.com/XylolabsInc/tensix-runner/tree/4643e3a330d8e5e4f9b9e2ecf6ba9015f36c9fa6
- tensix-kernels (revisión referenciada): https://github.com/XylolabsInc/tensix-kernels/tree/d402c27338b8f267a45f9dcf790f3bef5800e62b
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Repositorio tensix-bfp-gptq (recursos gráficos referenciados): https://github.com/XylolabsInc/tensix-bfp-gptq
