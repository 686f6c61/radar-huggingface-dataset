# WaveCut/Qwen3.8-27B-Uncensored-HauhauCS-Aggressive-DFlash2-NInfer-all

## Resumen

WaveCut/Qwen3.8-27B-Uncensored-HauhauCS-Aggressive-DFlash2-NInfer-all es un artefacto de un solo fichero (formato `.ninfer`, v3) que empaqueta el ajuste comunitario sin censura HauhauCS/Qwen3.8-27B-Uncensored-HauhauCS-Aggressive-MTP-GGUF como modelo objetivo, junto con el modelo borrador oficial z-lab/Qwen3.8-27B-DFlash2 como compañero de decodificación especulativa DFlash2. Lo publica el usuario WaveCut (iamwavecut) y está pensado para ejecutarse exclusivamente en NInfer-all, un fork propio del motor de inferencia NInfer.

El problema que resuelve es doble: por un lado, distribuir en un único contenedor un modelo conversacional de 27B con capacidades de visión, cabeza MTP nativa y decodificación especulativa DFlash2, cuantizado en groupwise-int (mezcla de bf16, fp32 y tensores q4/q5/q6/q8) para caber en GPU de consumo; por otro, ofrecer una alternativa sin filtros de contenido (tune "Aggressive") para equipos que necesitan respuestas sin rechazos. Es relevante ahora porque la receta `qwen3_8_27b-v2` es la primera con payload DFlash2 y porque el repo tiene 5.023 descargas y 8 likes desde su creación en septiembre de 2026, con actualización el 24 de diciembre de 2026.

El paquete pesa 20,4 GB, se publica bajo licencia Apache 2.0 y expone el pipeline `image-text-to-text` a través de la librería `ninfer`. Los idiomas soportados no están declarados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con cabeza NextN/MTP nativa y modelo borrador DFlash2 para decodificación especulativa (receta `qwen3_8_27b-v2`); pipeline image-text-to-text (texto + visión) |
| Parametros totales | 27B (según el nombre del modelo); no disponible el desglose exacto |
| Parametros activos | No aplica / no disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la información; el ejemplo de arranque usa `--max-context 32768` |
| Tipos de cuantizacion | Groupwise-int: tensores bf16 (627), fp32 (96), int32 (1), q4_g64_fp16 (183), q5_g64_fp16 (246), q6_g64_fp16 (1), q8_g32_fp16 (30) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor propietario `.ninfer` v3 (un solo fichero de 20.437.571.568 bytes, SHA-256 `cc96e6b0ecc3644a878c4045d4ee73dce217f22fe8e3e6d52ee11c2ddd225ffe`); contiene 1190 objetos (1184 tensores, 6 recursos de frontend) y 1513 bindings |

## Arquitectura y entrenamiento

El artefacto es una conversión de pesos, no un entrenamiento desde cero. La fuente del modelo objetivo es el GGUF Q8_K_P de HauhauCS Aggressive (matrices `Q8_0`, q/k/v de atención y lm_head en BF16, tensores de control F32) más el `mmproj` BF16 de la release. El borrador proviene de `z-lab/Qwen3.8-27B-DFlash2` en la revisión `50307d4c4cde6860d4eee73e2547cd786fe8e8a4`, byte a byte idéntico a `nerkyor/.../BF16/DFlash2-FP8/model.safetensors` (sha256 `67fc76d6…`). La conversión se hizo con `ninfer tools.convert.qwen3_8_27b.convert`, receta `qwen3_8_27b-v2`, revisión del conversor `487f89773f07cb18a2fb841fe0971ec9634d409b`, y el contenedor se actualizó de v2 a v3 con `tools/upgrade_ninfer_v2_to_v3.py` sin modificar los pesos.

Técnicamente destaca que se preserva la cabeza NextN/MTP del tune, por lo que funcionan tanto `--spec mtp` como `--spec dflash2`, y que se incluye la cabeza de propuesta de 131.072 filas para `--lm-head-draft`. No hay datos en la información disponible sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO del modelo base.

## Capacidades

- Generación de texto y razonamiento multi-turno en el modelo conversacional Qwen3.8-27B.
- Capacidad de visión: el paquete incluye los componentes Vision y el `mmproj`; se ha verificado la descripción correcta de una imagen de gráfico con `--vision`.
- Modo de pensamiento: existe una configuración `dflash2_think` en los datos de rendimiento del autor, que indica soporte de razonamiento extendido mediante etiquetas think.
- Decodificación especulativa: soporte de dos vías, MTP (NextN) y DFlash2, con borrador dedicado y cabeza de propuesta para `--lm-head-draft`.
- Servidor compatible con las APIs de OpenAI y Anthropic en `http://localhost:8080/v1`, lo que habilita tool calling y function calling desde clientes estándar.
- Ejecución multimodal image-text-to-text con opción `--vision`.
- El tune "Uncensored / Aggressive" elimina los rechazos de contenido del modelo original.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documentan capacidades de audio ni de generación de imágenes.

## Casos de uso

- Atención al cliente automatizada: el servidor compatible con OpenAI/Anthropic permite sustituir directamente los endpoints existentes; el contexto configurable (`--max-context 32768` en el ejemplo) cubre conversaciones multi-turno con historial largo.
- Generación de código asistida en CI/CD: al exponer la API estándar, puede integrarse como servicio de revisión o generación de parches desde scripts, con tool calling para invocar herramientas del pipeline.
- Análisis de documentos y gráficos: la capacidad de visión verificada sobre imágenes de gráficos permite extraer conclusiones de capturas de dashboards, informes escaneados o figuras en PDF convertidas a imagen.
- Investigación y red teaming en seguridad: la variante sin censura está orientada a escenarios donde los rechazos del modelo alineado impiden evaluar respuestas, por ejemplo en auditorías de contenido o estudios de sesgo.
- Prototipado local en estación de trabajo con GPU de consumo: el peso de 20,4 GB y las cuantizaciones q4/q5/q8 permiten desplegar el modelo en RTX 3090, RTX 4090 y RTX 5090, que son las GPU que etiqueta el autor.
- Inferencia de baja latencia con decodificación especulativa: activando `--spec dflash2` se reduce el coste de decodificación por token en tareas de generación larga, útil en asistentes interactivos.
- Experimentación con decodificación especulativa: el artefacto empaqueta objetivo, borrador, cabeza MTP y cabeza de propuesta en un solo fichero, lo que simplifica comparar MTP frente a DFlash2 frente a decodificación plana con las mismas pesas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí reporta datos de decodificación medidos en la primera release (v2) sobre NInfer stock `487f8977`, CUDA 13.1, en una RTX PRO 4500 Blackwell (32 GB, sm_120):

| Modo | Decodificacion | Aceptacion | Tokens por ronda |
|---|---|---|---|
| Plano (sin especulacion) | 43,8 tok/s | No aplica | No aplica |
| `dflash2` | 59,8 tok/s | 27,2 % | 2,90 |
| `dflash2_think` | 112,1 tok/s | 64,3 % | 5,50 |

Nota: estas cifras corresponden a la v2 sobre NInfer stock; para la v3 sobre NInfer-all solo se documenta una verificación de humo (smoke test) con respuestas coherentes en RTX 5090, sin valores de throughput.

## Requisitos de hardware

- VRAM estimada: el contenedor ocupa 20,4 GB en disco; con 32 GB de VRAM se ejecuta la versión v2 con la configuración probada (RTX PRO 4500 Blackwell), por lo que se sitúa en torno a ese umbral, sin dato exacto de VRAM pico publicado.
- GPU recomendadas por el autor: RTX 3090, RTX 4090 y RTX 5090 (etiquetas del repo). NInfer-all soporta NVIDIA desde Pascal hasta Blackwell; la imagen `cuda12.9` está indicada para Pascal y Volta.
- Cabe en GPU de consumo: sí, en la generación RTX 3090/4090/5090 según las etiquetas del proyecto, siempre que la VRAM alcance para los 20,4 GB del artefacto más la caché de contexto.
- Despliegue: exclusivamente NInfer-all (fork de iamwavecut/ninfer), mediante releases de GitHub o la imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4`; se ofrece servidor compatible con OpenAI y Anthropic. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI con este formato.
- Latencia y throughput: 43,8 tok/s en modo plano, 59,8 tok/s con DFlash2 y 112,1 tok/s con DFlash2 en modo think, medidos en RTX PRO 4500 Blackwell (32 GB) con la v2.
- El upstream NInfer no soporta este artefacto; la v2 requería NInfer stock, que solo compila para RTX 5090.

## Comparativa con modelos similares

No hay datos de benchmarks publicados que permitan comparar rendimiento. A continuación se comparan alternativas de la misma familia extraídas de la información disponible:

| Modelo | Parametros | Contexto | Formato | Licencia | Motor | Notas |
|---|---|---|---|---|---|---|
| WaveCut/Qwen3.8-27B-Uncensored-HauhauCS-Aggressive-DFlash2-NInfer-all (este) | 27B | No disponible (`--max-context 32768` en ejemplo) | `.ninfer` v3 (groupwise-int) | Apache 2.0 | NInfer-all | Objetivo + borrador DFlash2 + MTP en un fichero; visión incluida |
| HauhauCS/Qwen3.8-27B-Uncensored-HauhauCS-Aggressive-MTP-GGUF | 27B | No disponible | GGUF | Apache 2.0 (según este repo) | llama.cpp y compatibles | Modelo base del empaquetado; sin borrador especulativo propio |
| z-lab/Qwen3.8-27B-DFlash2 | No disponible (borrador) | No disponible | safetensors BF16 / FP8 | No disponible | NInfer (payload DFlash2) | Borrador oficial de decodificación especulativa |

## Limitaciones y advertencias

- Dependencia estricta de NInfer-all: el artefacto no funciona con NInfer upstream ni con otras herramientas de inferencia; el formato `.ninfer` v3 es propietario.
- Es una cuantización con pérdida: los tensores de matrices están en q4/q5/q6/q8 groupwise-int, lo que puede degradar precisión frente al modelo original en tareas sensibles.
- El tune sin censura y "Aggressive" puede producir contenido no apto para todos los públicos; se debe evaluar el riesgo legal y reputacional antes de exponerlo a usuarios finales.
- Riesgo de alucinación inherente a un modelo de 27B cuantizado, agravado porque el autor no reporta métricas de precisión por tarea.
- Idiomas soportados no declarados: no hay garantía documentada de calidad multilingüe.
- Licencia Apache 2.0 del artefacto, pero las licencias del modelo base y del borrador no se detallan en la información; conviene verificarlas por separado antes de uso comercial.
- El proyecto depende de financiación personal del autor para alquiler de GPU; el mantenimiento de NInfer-all no está garantizado.
- No se publican resultados de benchmarks, por lo que la elección frente a alternativas debe basarse en pruebas propias.
- La verificación sobre RTX 5090 con la v3 se limitó a un smoke test, no a mediciones de rendimiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/WaveCut/Qwen3.8-27B-Uncensored-HauhauCS-Aggressive-DFlash2-NInfer-all
- Modelo base (GGUF, HauhauCS Aggressive): https://huggingface.co/HauhauCS/Qwen3.8-27B-Uncensored-HauhauCS-Aggressive-MTP-GGUF
- Modelo borrador DFlash2: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
- NInfer upstream: https://github.com/Neroued/ninfer
- NInfer-all (fork del autor): https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Imagen Docker: ghcr.io/iamwavecut/ninfer-all:cuda13.4 (y `cuda12.9` para Pascal y Volta)
- Contacto del autor para patrocinio: https://selit.ski/#contact
- Repositorio del borrador en formato FP8/BF16: `nerkyor/.../BF16/DFlash2-FP8/model.safetensors` (referencia citada en la model card; no se incluye URL directa en la información disponible)
