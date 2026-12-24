# willyb23/Muse-Glimmer-1.5-30B

## Resumen

Muse Glimmer 1.5 30B en formato NVFP4 es un modelo multimodal de tipo imagen-texto-a-texto de Meta, publicado en pesos cuantizados NVFP4 bajo licencia Apache 2.0. La ficha de `willyb23/Muse-Glimmer-1.5-30B` no contiene un modelo nuevo, sino una receta de despliegue para vLLM que permite ejecutar los pesos oficiales y el modelo borrador (*drafter*) de Meta en una única GPU RTX 5090 de 32 GB, con una ventana de contexto de 262.144 tokens.

La receta se centra en agentes de programación: combina decodificación especulativa DFlash de Meta con una caché KV de 4 bits (`nvfp4_swa_fp8`), lo que eleva la velocidad de generación de código de 83 tok/s a 296-310 tok/s con una sola petición y permite servir hasta ocho peticiones concurrentes con 675-692 tok/s agregados. El repositorio incluye únicamente el Dockerfile, dos parches y las pruebas; los pesos se descargan aparte de los repositorios oficiales de Meta.

Es relevante ahora porque demuestra que un modelo de 30B con visión, tool calling y razonamiento configurable puede operar en hardware de consumo Blackwell con un consumo medido de 422 W y 58 °C bajo carga, manteniendo el rendimiento en benchmarks (GSM8K 97,6 %, MMLU-Pro 83,3 %) sin degradación significativa frente a la caché BF16.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (imagen-texto-a-texto); detalles internos no disponibles |
| Parámetros totales | 30B (según nombre del modelo); número exacto no disponible |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantización | NVFP4 para pesos y caché KV (`nvfp4_swa_fp8`); caché BF16 como alternativa |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | NVFP4 de Meta (compatible con vLLM); safetensors no confirmado |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base (número de capas, tipo de atención, cabezas, o si emplea atención lineal o atención deslizante). Sí se confirma que es un modelo multimodal de tipo imagen-texto-a-texto, que soporta cuatro niveles de esfuerzo de razonamiento (`low`, `medium`, `high`, `xhigh`) y que "siempre piensa primero", lo que implica un modo de razonamiento con etiquetas think antes de emitir la respuesta final.

En el plano del despliegue, la receta añade dos elementos técnicos destacables: la decodificación especulativa con DFlash-2, el modelo borrador de Meta que propone hasta 15 tokens por paso (la receta configura 11, y el autor compara 15, 11 y 8 mostrando distintos compromisos entre petición única y concurrencia); y una caché KV cuantizada a 4 bits con atención deslizante en FP8 (`nvfp4_swa_fp8`), que reduce el espacio de memoria de la caché y hace viable la ventana de 262K en 32 GB. No hay datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Generación de texto y código, con velocidad medida de 296-310 tok/s escribiendo código en petición única.
- Razonamiento configurable en cuatro niveles (`low`, `medium`, `high`, `xhigh`), con modo de pensamiento previo obligatorio.
- Entrada de imágenes (pipeline image-text-to-text).
- Tool calling y function calling con parser propio (`muse_glimmer`) y selección automática de herramientas.
- Comportamiento de agente de programación: lectura de módulos, edición y ejecución de pruebas en repositorios de 38K tokens en contexto, con 60/60 tareas superadas.
- Salida en JSON schema.
- Manejo de contextos largos: recuperación de una línea en listas de 7K a 95K tokens con 30/30 aciertos.
- Capacidad multilingüe: no disponible (los idiomas no están declarados en la model card).

## Casos de uso

- Agente de programación autónomo en CI/CD: con 262K de contexto puede cargar un repositorio completo, usar herramientas de lectura y edición y ejecutar pruebas; la receta reporta 3,7-3,9 s por tarea con un agente y 4,9-5,2 s con cuatro agentes concurrentes.
- Asistencia de código interactiva en local: integrado como servidor compatible con la API de vLLM en `127.0.0.1:8000`, sirve a un IDE o CLI de programación con 296-310 tok/s en petición única y 675-692 tok/s agregados con ocho peticiones.
- Revisión de código sobre repositorios grandes: la ventana de 262K tokens y la caché NVFP4 permiten inspeccionar ficheros y módulos extensos sin troceado agresivo, con lectura de prompts largos a 5.400-8.600 tok/s.
- Extracción estructurada de información multimodal: el soporte de JSON schema y de entrada de imágenes permite procesar capturas, diagramas o documentos escaneados y devolver campos validados.
- Automatización de tareas de razonamiento por lotes: el modelo admite decodificación especulativa y concurrencia (hasta ocho secuencias configuradas), adecuado para procesar lotes de preguntas con esfuerzo de razonamiento ajustable según coste y precisión.
- Búsqueda y QA sobre documentos muy largos: la recuperación exacta en listas de hasta 95K tokens y la ventana de 262K lo hacen apto para consultar manuales, normativas o bases de conocimiento extensas en una sola pasada.
- Despliegue en estación de trabajo con GPU de consumo: con unos 28,4 GiB de VRAM ocupados en una RTX 5090, puede convivir con un entorno de escritorio y servir como backend local de asistentes con herramientas.

## Benchmarks y rendimiento

Resultados reportados por el autor de la receta (2026-12-19, RTX 5090 con undervolt a 425 W):

| Prueba | Sin borrador (caché BF16) | Con esta receta |
|---|---|---|
| Escritura de código, una petición | 83 tok/s | 296-310 tok/s |
| Escritura de prosa, una petición | 83 tok/s | 164-167 tok/s |
| Cuatro peticiones simultáneas, total | no disponible | 517-521 tok/s |
| Ocho peticiones simultáneas, total | no disponible | 675-692 tok/s |
| GSM8K (500) | 98,0 % | 97,6 % |
| MMLU-Pro (300) | 82,3 % | 83,3 % |
| Recuperación de una línea en listas de 7K-95K tokens (30) | no disponible | 30 aciertos |

Comparativa de velocidad por longitud de entrada frente a las cifras publicadas por Meta:

| Entrada | Meta, escritura | Receta, temp. 0 | Receta, temp. 1 | Meta, lectura | Receta, lectura |
|---|---|---|---|---|---|
| 128 tokens | 259 tok/s | 243 | 193 | no disponible | no disponible |
| 8K | 246 tok/s | 262 | 198 | 11.600 tok/s | 8.600 tok/s |
| 32K | 227 tok/s | 276 | 188 | 10.000 tok/s | 7.700 tok/s |
| 128K | 162 tok/s | 199 | 179 | 6.800 tok/s | 5.400 tok/s |

Las diferencias en GSM8K y MMLU-Pro entre configuraciones son estadísticamente no significativas según el autor (p = 0,69 en ambos). El autor advierte que las cifras de Meta proceden de textos distintos y de una tarjeta con límite de potencia no declarado, por lo que la comparación es orientativa.

## Requisitos de hardware

- VRAM: la receta ocupa unos 28,4 GiB en una RTX 5090 de 32 GB con `--gpu-memory-utilization 0.85` y una caché KV de 7.516.192.768 bytes.
- GPU objetivo: RTX 5090 (Blackwell) con NVFP4; no se documenta funcionamiento en A100, H100 u otras GPU sin soporte nativo de NVFP4.
- Consumo: 422 W de media bajo carga con undervolt a 425 W (de serie 575 W); temperatura de 58 °C o inferior.
- Cabe en GPU de consumo: sí, en RTX 5090; no hay datos para tarjetas con menos de 32 GB.
- Despliegue: vLLM dentro de un contenedor Docker construido desde el repositorio; los pesos y el modelo borrador se descargan por separado con `hf download` en revisiones fijadas.
- Latencia: agente de programación con contexto de 38K a 3,7-3,9 s por tarea (un agente) y 4,9-5,2 s (cuatro agentes); espera por paso de 0,14-0,19 s.
- Arranque: la primera ejecución compila kernels de GPU y tarda unos cinco minutos; con el volumen `glimmer-cache` las siguientes tardan uno o dos minutos.
- Muestreo recomendado por Meta: temperatura 1.0, top_p 0.95, top_k 64.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| willyb23/Muse-Glimmer-1.5-30B (esta receta) | 30B | 262.144 | 296-310 tok/s en código, GSMA8K 97,6 %, MMLU-Pro 83,3 % | Apache 2.0 | vLLM en RTX 5090 |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4 | 30B | 262.144 | 259 tok/s a 128 tokens, 162 tok/s a 128K según Meta | Apache 2.0 (según esta ficha) | Pesos oficiales NVFP4 |
| JMNI-Labs/Muse-Glimmer-1.5-30B-FLARE | 30B | Caché para 1,79M tokens (según su ficha) | Mediana de 320,9 tok/s en su prueba de código; 7.009 tok/s leyendo 128K | no disponible | Paquete alternativo para RTX 5090 |

La comparativa con modelos de la misma categoría (30B multimodales) no está disponible en la información proporcionada; las tres entradas son variantes del mismo modelo base con distintas recetas de despliegue.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible.
- Riesgo de alucinación: no se cuantifica; el modelo mantiene precisión de 97,6 % en GSM8K y 83,3 % en MMLU-Pro, lo que implica errores residuales en tareas de razonamiento.
- Idiomas soportados no declarados: no se puede garantizar calidad en castellano u otros idiomas sin evaluarlo.
- Restricción de hardware: depende de NVFP4 y de GPU Blackwell; en tarjetas Ampere, Ada o Hopper el formato puede no ser ejecutable directamente.
- Memoria: con 28,4 GiB ocupados, no deja espacio para un segundo modelo en la misma GPU; solo para un entorno de escritorio.
- La receta está orientada a una sola GPU y a un caso de uso concreto (agentes de código); no es un paquete generalista de despliegue.
- La primera puesta en marcha exige compilar kernels (unos cinco minutos) y fijar revisiones concretas de los repositorios de Meta.
- La licencia Apache 2.0 de esta receta no necesariamente cubre los pesos base y el modelo borrador, que deben verificarse en sus repositorios originales.
- El autor reconoce que esta configuración no es la más rápida publicada; JMNI-Labs/FLARE reporta cifras superiores en su propia prueba, no ejecutada por el autor.
- Las comparaciones de velocidad con Meta se realizaron con textos distintos y sin conocer el límite de potencia de la tarjeta de referencia.

## Enlaces

- https://huggingface.co/willyb23/Muse-Glimmer-1.5-30B
- https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- https://research.meta.ai/blog/muse-glimmer-1-5
- https://huggingface.co/JMNI-Labs/Muse-Glimmer-1.5-30B-FLARE
