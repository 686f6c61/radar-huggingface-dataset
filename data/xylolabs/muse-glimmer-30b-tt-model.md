# Xylolabs/Muse-Glimmer-30B-tt-model

## Resumen

Muse-Glimmer-30B-tt-model es un paquete de despliegue que permite ejecutar el modelo de lenguaje Muse-Glimmer-30B (propiedad de `meta-models`, con pesos bajo licencia Apache 2.0) sobre aceleradores Tensix Blackhole de Tenstorrent. El paquete lo publica Xylolabs, que aporta el empaquetado, los kernels (`tensix-runner`, `tensix-kernels`) y la integración con `tt-model-manager` para levantar un servidor HTTP compatible con la API de OpenAI. El modelo base es un transformer de 30B parámetros orientado a generación de texto y con soporte de llamada a herramientas.

El interés de esta ficha está en que no es un modelo nuevo, sino una distribución optimizada para hardware no convencional: pesos cuantizados en `bfp4-packed` (block floating point de 4 bits, 23,41 GB) ejecutados por chips Blackhole `P150`/`p300c`, con resultados medidos en un QuietBox 2 de 4 chips. Para desarrolladores, es un caso de estudio de cuantización específica de acelerador (BFP4 vía GPTQ) y de portabilidad de modelos de 30B a plataformas que no son GPUs NVIDIA.

La información disponible es limitada: la model card describe la ejecución y el rendimiento, pero no detalla arquitectura interna, longitud de contexto nativa del modelo base, idiomas, datos de entrenamiento ni benchmarks de calidad. Esos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer, 30B, según nomenclatura y pipeline text-generation) |
| Parametros totales | 30B (según nombre del modelo base; no se detalla la cifra exacta) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Contexto de servicio limitado a `max_model_len = 4224` en el servidor incluido; contexto nativo del modelo base: no disponible |
| Tipos de cuantizacion | bfp4-packed (block floating point 4 bits, cuantización GPTQ generada por tensix-bfp-gptq); pesos en 23,41 GB |
| Idiomas soportados | no disponible (el campo languages no aparece en la model card) |
| Licencia | Apache 2.0 (scripts y manifiesto del bundle y pesos del modelo base) |
| Formato de pesos | `bfp4-packed/` (formato propietario para Tensix); repositorio de pesos separado: Xylolabs/Muse-Glimmer-30B-Tenstorrent-Tensix |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura del modelo base Muse-Glimmer-30B, ni el número de tokens de entrenamiento, composición del dataset, ni si hubo RLHF o DPO. Lo único documentado es el stack de inferencia: pesos cuantizados a BFP4 mediante un flujo de GPTQ (`tensix-bfp-gptq`), ejecutados con `tensix-runner` y `tensix-kernels` sobre `ttnn==0.83.0`. El servidor expone una única petición concurrente (`max_num_seqs = 1`) y compila kernels TT-NN en el primer arranque; los arranques siguientes midieron 141 segundos en 4 núcleos de un Ryzen 9 9950X. El bundle se distribuye vía `tt-model-manager` (caché y catálogo de modelos `tt-model-cache` / `tt-model-catalog`).

La innovación técnica destacable es el formato BFP4 *packed*: cuantización en bloque (block floating point) de 4 bits, que reduce los pesos a 23,41 GB y explota la unidad de producto matricial de Tensix. En la configuración de 4 chips se reporta `d4096: 49,92` como nota de rendimiento. No hay información sobre decodificación especulativa, atención lineal ni otras optimizaciones del modelo base.

## Capacidades

- Generación de texto (texto a texto), según pipeline `text-generation` y "Serves the text model: text in, text out".
- Soporte de llamada a herramientas: hay un modo de comprobación `tt-model check --tools` y una entrada de changelog que menciona la preservación de tipos de argumentos en las llamadas a herramientas y el manejo de listas y cadenas de parada en streaming.
- Servidor compatible con OpenAI HTTP, lo que permite integrarlo con clientes y agentes estándar.
- Streaming de respuestas (con correcciones recientes sobre listas y cadenas de parada).
- Capacidades de agente: el quickstart está pensado para agentes de codificación que ejecutan el bundle mediante instrucciones.
- Multilingüismo: no disponible.
- Visión, audio y razonamiento multi-paso: no disponible.

## Casos de uso

- Despliegue en hardware Tenstorrent: el caso principal es servir un modelo de 30B en un Blackhole P150 o un QuietBox 2, entornos donde no se quiere depender de GPUs NVIDIA ni de CUDA.
- Evaluación de cuantización BFP4: permite medir el impacto de la cuantización a 4 bits bloqueados frente a los pesos originales, usando el repositorio de pesos y las métricas de divergencia KL referenciadas.
- Integración en pipelines de agentes de código: el bundle se instala con dos comandos (`tt-model pull` y `tt-model serve`) y el quickstart está redactado para que un agente de codificación lo ejecute, lo que facilita automatizar pruebas de modelos en infraestructura propia.
- Servidor de inferencia interno compatible con OpenAI: con `max_num_seqs = 1` y 4224 tokens de contexto, encaja en prototipos de baja concurrencia (chat asistente, resúmenes cortos, clasificación) donde la latencia de un solo usuario es el criterio principal.
- Investigación de rendimiento energético: los datos publicados (274,2 W, 4,985 J/token, TTFT de 237,1 ms) permiten comparar coste energético por token frente a GPUs con la misma cuantización.
- Validación de kernels Tensix: los repositorios `tensix-runner` y `tensix-kernels` se pueden usar como base para portar otros modelos de la familia Muse-Glimmer u otros 30B al mismo stack `ttnn`.
- Demostraciones offline en equipos locales: al no requerir GPU, es un punto de partida para demostraciones en máquinas con un chip Blackhole y Linux x86_64.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card únicamente aporta medidas de inferencia:

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | Prefill (tok/s) | Generación (tok/s) | Potencia (W) | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p300x2 | 512 | 128 | 1 | 237,1 | 2159,5 | 51,01 | 274,2 | 4,985 | bfp4-packed en 4 chips (d4096: 49,92) |

Medido en QuietBox 2 (4x Blackhole `p300c`, 180 W TDP, `ttnn==0.83.0`). Para divergencia KL y precisión en comprobación de respuestas se remite al repositorio Xylolabs/Muse-Glimmer-30B-Tenstorrent-Tensix, sin cifras en esta card.

## Requisitos de hardware

- Acelerador obligatorio: Blackhole `P150` (1 chip) según la descripción, con el perfil medido en 4x Blackhole `p300c` (QuietBox 2). No se documenta soporte de GPU convencional.
- Memoria ocupada por pesos: 23,41 GB en `bfp4-packed/`.
- Entorno: Linux x86_64, TT-KMD >= 2.11, `tt-model-manager` (`tt-model`), `ttnn==0.83.0`; el `install.sh` provisiona SFPI 7.96.0 en el entorno virtual del bundle.
- Tiempo de arranque: la primera ejecución compila kernels TT-NN; una ejecución posterior tardó 141 s en 4 núcleos de Ryzen 9 9950X.
- Rendimiento: 51,01 tokens/s de generación y 2159,5 tokens/s de prefill con ISL 512 / OSL 128 y un usuario; 274,2 W y 4,985 J/token en el perfil p300x2.
- No cabe en una GPU de consumo: no hay soporte CUDA/ROCm documentado y el formato BFP4 es propio de Tensix. Opciones de despliegue: vLLM (mencionado en tags), servidor HTTP OpenAI de `tensix-runner` y gestión con `tt-model-manager`. llama.cpp, Ollama y TGI no están documentados.

## Comparativa con modelos similares

No se han publicado datos comparativos en la información disponible. La única referencia directa es el modelo base original:

| Modelo | Parámetros | Contexto | Formato | Hardware | Licencia |
|---|---|---|---|---|---|
| Xylolabs/Muse-Glimmer-30B-tt-model | 30B | 4224 en servicio (nativo no disponible) | bfp4-packed (23,41 GB) | Blackhole P150 / 4x p300c | Apache 2.0 |
| meta-models/Muse-Glimmer-30B | 30B | no disponible | no disponible | no disponible | Apache 2.0 |
| Otros modelos de ~30B de texto | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantización BFP4 es agresiva (4 bits en bloque); sin cifras de KL ni de precisión en esta card, el impacto en calidad debe verificarse en el repositorio de pesos antes de producción.
- El servidor está limitado a `max_num_seqs = 1` y `max_model_len = 4224`, lo que impide concurrencia y restringe casos con contexto largo.
- Hardware muy específico: requiere Linux x86_64, Blackhole P150, TT-KMD >= 2.11 y el stack `tt-model`. No hay despliegue documentado en GPU.
- La primera ejecución compila kernels TT-NN (141 s en un Ryzen 9 9950X); el arranque no es instantáneo.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent.
- Idiomas, sesgos, riesgo de alucinación y datos de entrenamiento no están documentados; no hay evidencia publicada de robustez multilingüe.
- Licencia Apache 2.0 en scripts, manifiesto y pesos según el modelo base; conviene revisar `LICENSE` y `NOTICE` del bundle (Copyright 2026 Jiyong Youn y Xylolabs Inc.) para obligaciones de atribución en uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, señal de validación comunitaria nula.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Muse-Glimmer-30B-tt-model
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Pesos cuantizados: https://huggingface.co/Xylolabs/Muse-Glimmer-30B-Tenstorrent-Tensix
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/muse-glimmer-30b-tt-model/
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/98ae17d6c2b9bad94034a73c509fbe0fcc66db46
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels/tree/582b58443399f43a3aa73cb087e433bcfeaf4656
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
