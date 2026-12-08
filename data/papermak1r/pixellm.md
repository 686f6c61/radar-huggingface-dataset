# PaperMak1r/PixeLLM

## Resumen

PixeLLM es un sistema de generación de imágenes en espacio de píxeles presentado en NeurIPS 2026 por Guiwei Zhang, Tianyu Zhang, Yalong Bai, Ying Ba, Zichang Tan y Yang Yang. Se compone de dos modelos acoplados: un modelo de lenguaje autorregresivo (PixeLLM-AR) que escribe una imagen como 256 códigos discretos, y un decodificador de difusión en espacio de píxeles (PixeLLM-JiT-H) que renderiza esos códigos en una imagen RGB de 256×256. El sistema aborda la generación condicionada por clase sobre ImageNet y también incluye una variante texto-a-imagen a 512×512 (PixeLLM-T2I-AR + PixeLLM-T2I-JiT-H).

La innovación central es la serialización espectral: en lugar de predecir píxeles o tokens de un VAE, el modelo autorregresivo genera 8×8 posiciones × 4 bandas de Haar (LL, LH, HL, HH), con un codebook de 16.384 entradas por banda. El decodificador JiT-H aplica después una transformada inversa de Haar sobre los códigos y los usa como contexto para un ODE de flujo con 50 pasos de Heun. El resultado es un gFID-50K de 1,589 sobre ImageNet 256×256 y un Soft-TIFA AM de 74,55 en GenEval2, cifras competitivas para un sistema de este tamaño.

El modelo autorregresivo reutiliza la arquitectura Qwen3.5 (32 capas, atención lineal gated-delta en 24 de ellas) con 4,37 B parámetros y un vocabulario extendido de 313.856 tokens que incluye 4 × 16.384 tokens de código de imagen. El decodificador es un JiT-H/16 de 1,01 B parámetros. El repositorio de Hugging Face ocupa 26,9 GB y contiene cuatro subcarpetas de pesos más un fichero SHA256SUMS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: LM autorregresivo Qwen3.5 (24 capas de atención lineal gated-delta + 8 de atención completa) + decodificador de difusión JiT-H/16 en espacio de píxeles |
| Parametros totales | PixeLLM-AR: 4,37 B (más 0,33 B del vision tower no usado); PixeLLM-JiT-H: 1,01 B (incluye 4 codebooks de 16.384 × 768) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible explícitamente; la salida son 256 tokens de código |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16 para el AR y fp32 para el decodificador) |
| Idiomas soportados | no disponible (el prompt de clase usa nombres de clase ImageNet en inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors (AR en formato transformers `qwen3_5`, bf16; decodificador con `config.json` + `model.safetensors`, fp32) |

## Arquitectura y entrenamiento

PixeLLM-AR es un LM causal basado en Qwen3.5 (`Qwen3_5ForConditionalGeneration`) con 32 capas, hidden size 2560 y una mezcla de 24 capas de atención lineal gated-delta y 8 de atención completa. El vocabulario de 313.856 tokens combina el vocabulario textual con 4 × 16.384 tokens de código de imagen (`<ll_i>`, `<lh_i>`, `<hl_i>`, `<hh_i>`) a partir del id 248320. El prompt sigue la plantilla de chat de Qwen y la salida son 256 tokens de código en orden LL₀ LH₀ HL₀ HH₀ LL₁ …, restringiendo el muestreo en cada paso a la banda correspondiente. El checkpoint incluye además el vision tower de Qwen3.5 (0,33 B) solo para que la clase estándar cargue el modelo; PixeLLM no lo utiliza.

El decodificador PixeLLM-JiT-H es un JiT-H/16 (depth 32, hidden size 1280, 16 cabezas, patch 16) de 1,01 B parámetros. Los 256 códigos se buscan en los codebooks, se les aplica la transformada inversa de Haar y se convierten en 256 tokens de contexto que se concatenan a los tokens de imagen ruidosa. La etiqueta de clase entra por adaLN y 32 tokens in-context, con la etiqueta 1001 como nula para classifier-free guidance. El muestreo es un ODE de flujo de t=0 a t=1 con método de Heun y 50 pasos, aplicando CFG de escala 3 para t ∈ (0,1]. La variante T2I usa JiT-H/32 a 512×512 (patch 32) con condicionamiento solo por códigos y CFG de escala 5. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de imágenes condicionada por clase sobre ImageNet 256×256 (1.000 clases).
- Generación texto-a-imagen a 512×512 mediante el par PixeLLM-T2I-AR + PixeLLM-T2I-JiT-H.
- Generación autorregresiva de códigos de imagen con serialización espectral (4 bandas de Haar por posición).
- Decodificación de códigos a píxeles mediante difusión de flujo con 50 pasos de Heun.
- Control de fidelidad mediante classifier-free guidance (escala 3 para clase, 5 para T2I, 7 para el AR de T2I).
- Muestreo configurable con min-p (0,02 en la variante de clase) y temperatura (1 en T2I).
- No se documentan tool calling, function calling, agentes, capacidades multilingües ni modo thinking.

## Casos de uso

- Generación de imágenes sintéticas para aumento de datos en clasificación ImageNet: el modelo puede producir lotes de 50 imágenes por clase con el protocolo gFID documentado, útil para entrenar o evaluar clasificadores con datos sintéticos controlados por clase.
- Investigación en modelos generativos en espacio de píxeles: la serialización espectral y el decodificador de flujo permiten estudiar alternativas a los VAE latentes en pipelines autorregresivos, comparando gFID directamente contra basura como JiT o VAR.
- Evaluación de métricas de generación: el repositorio incluye `scripts/run_gfid.sh` y `scripts/run_geneval2.sh`, por lo que sirve como banco de pruebas reproducible para protocolos gFID-50K y Soft-TIFA.
- Prototipado de texto-a-imagen a 512×512: la variante T2I permite generar imágenes a partir de prompts cortos con un pipeline de dos etapas (AR + decodificador) y control de CFG, adecuado para demos y experimentos de alineación prompt-imagen.
- Estudio de decodificadores de difusión condicionados por códigos discretos: el JiT-H con codebooks de 16.384 × 768 y transformada inversa de Haar es un componente reutilizable para investigar decodificación de tokens visuales.
- Generación condicionada por clase en entornos de investigación con una sola GPU: al ocupar el AR 9,4 GB en bf16 y el decodificador 4,0 GB en fp32, el sistema completo cabe en GPUs de 24 GB para inferencia por lotes pequeños.
- Reproducción de resultados de NeurIPS 2026: los scripts y el protocolo permiten replicar las cifras publicadas (gFID 1,589; Soft-TIFA AM 74,55) y verificar la integridad de los pesos con SHA256SUMS.

## Benchmarks y rendimiento

| Modelo | Tarea | Metrica | Resultado |
|---|---|---|---|
| PixeLLM-AR + PixeLLM-JiT-H | ImageNet 256×256, condicionado por clase | gFID-50K ↓ | 1,589 |
| PixeLLM-T2I-AR + PixeLLM-T2I-JiT-H | GenEval2 (800 prompts, Soft-TIFA oficial) | Soft-TIFA AM ↑ | 74,55 |
| PixeLLM-T2I-AR + PixeLLM-T2I-JiT-H | GenEval2 (800 prompts, Soft-TIFA oficial) | Soft-TIFA GM ↑ | 32,19 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni comparativas numéricas con otros modelos en las mismas métricas.

## Requisitos de hardware

- VRAM estimada para inferencia: PixeLLM-AR en bf16 ocupa 9,4 GB de pesos; PixeLLM-JiT-H en fp32 ocupa 4,0 GB. El sistema completo requiere aproximadamente 14-16 GB de VRAM sumando activaciones y buffers de muestreo.
- GPU recomendadas: A100, H100 o RTX 4090 para inferencia cómoda del par completo; RTX 3090 o GPUs de 24 GB también son suficientes para lotes pequeños.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB (RTX 3090, 4090) para el par AR + decodificador; en 16 GB puede requerir cuantización o descarga secuencial de etapas.
- Opciones de despliegue: el paquete `pixellm` del repositorio de código con PyTorch 2.11, transformers 5.14.1 y CUDA. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada; el decodificador usa 50 pasos de Heun, lo que domina el coste por imagen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PixeLLM | 4,37 B (AR) + 1,01 B (decoder) | 256×256 clase; 512×512 T2I | gFID-50K 1,589; Soft-TIFA AM 74,55 | no disponible | Hugging Face (PaperMak1r/PixeLLM) |
| JiT | no disponible | 256×256 | referencia de estadísticas gFID usada por PixeLLM | no disponible | repositorio LTH14/JiT |
| Qwen3.5 (base del AR) | ~4,37 B en esta variante | no disponible | no aplica (es LM, no generador de imágenes) | no disponible | transformers |

No se dispone de datos numéricos de otros generadores de imagen comparables en la información proporcionada para establecer una comparativa cuantitativa adicional.

## Limitaciones y advertencias

- La licencia no está especificada en la información disponible, por lo que no se puede confirmar el uso comercial.
- El modelo está entrenado principalmente para ImageNet 256×256 condicionado por clase; su generalización fuera de esas 1.000 clases no está documentada.
- La variante texto-a-imagen se limita a 512×512 y no se documentan capacidades multilingües ni de prompts largos.
- El checkpoint AR incluye un vision tower de Qwen3.5 (0,33 B) que no se usa; conviene tenerlo en cuenta al calcular memoria y al auditar los pesos.
- Riesgo de alucinación visual y de artefactos en la decodificación: el decodificador de difusión con 50 pasos y CFG fijo puede producir inconsistencias en escenas complejas; no se documentan evaluaciones de fidelidad fuera de GenEval2.
- No se documentan sesgos del dataset de entrenamiento ni medidas de mitigación.
- El sistema requiere dos modelos acoplados y codebooks específicos por variante (los códigos de PixeLLM-T2I-AR solo se decodifican con PixeLLM-T2I-JiT-H), lo que complica el despliegue y el versionado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria adicional.

## Enlaces

- Hugging Face: https://huggingface.co/PaperMak1r/PixeLLM
- Poster NeurIPS 2026: https://neurips.cc/media/PosterPDFs/NeurIPS%202026/149181.png
- Repositorio JiT (decodificador base): https://github.com/LTH14/JiT
- GenEval2: https://github.com/facebookresearch/GenEval2
- Paper (arXiv referenciado en tags): arxiv:2511.13720
