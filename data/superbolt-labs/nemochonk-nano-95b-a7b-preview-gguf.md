# superbolt-labs/NemoChonk-Nano-95B-A7B-Preview-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview en formato GGUF es una cuantización dinámica de la familia SuperBolt Dynamic, publicada por SuperBolt Labs a partir del modelo multimodal mistralai/NemoChonk-Nano-95B-A7B-Preview. Empaqueta un transformer híbrido Latent-MoE de aproximadamente 95.192 millones de parámetros totales con unos 7.000 millones activos por token, con soporte de entrada de imagen y texto (pipeline image-text-to-text) y un contexto configurado de 1.048.576 tokens.

La relevancia práctica del paquete está en su metodología de cuantización verificada: cinco cuantizaciones dinámicas se puntuaron frente al profesor nativo MXFP4-BF16 GGUF (54,04 GiB) con una puerta de liberación de KLD de 0,20 nats en cinco dominios, y cuatro niveles la superaron (SB-IQ4_XS, SB-Q3_K_XL, SB-IQ3_XXS y SB-Q2_K_XL), mientras que SB-IQ2_M (0,65650 nats) quedó retenido. El modelo base emplea una arquitectura híbrida con 40 bloques GGUF que combinan 32 subcapas Gated DeltaNet (SSM) y 8 subcapas de atención dispersa DSA, un MoE de 512 expertos enrutados (10 activos más 1 compartido) y acompañantes compactos de visión y MTP (multi-token prediction) de 7,91 GiB.

Con 25.459 descargas en el Hub y un tamaño de repositorio de 310,5 GB, el paquete está pensado para despliegue con llama.cpp, lo que permite ejecutar un modelo de casi 95B en hardware mucho menor que el necesario para BF16 gracias a los ~7B parámetros activos y a las cuantizaciones cuantizadas verificadas contra el profesor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal híbrido Latent-MoE (SSM Gated DeltaNet + atención dispersa DSA) |
| Parámetros totales | 95.192.439.439 (~95B) |
| Parámetros activos | ~7B por token (MoE con 10 expertos activos + 1 compartido de 512) |
| Longitud de contexto | 1.048.576 tokens (configurado) |
| Tipos de cuantización | GGUF dinámico: SB-IQ4_XS, SB-Q3_K_XL, SB-IQ3_XXS, SB-Q2_K_XL (SB-IQ2_M retenido, no liberado) |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiqueta `license: other`, con archivo LICENSE.md) |
| Formato de pesos | GGUF (llama.cpp), con acompañantes mmproj (visión) y mtp (multi-token prediction) en BF16 nativo y cuantizados |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal híbrido Latent-MoE. El bloque GGUF consta de 40 bloques y 72 subcapas Megatron: 32 subcapas Gated DeltaNet (SSM lineal) y 8 subcapas de atención dispersa DSA situadas en los bloques 3, 7, 12, 17, 22, 27, 32 y 36. La atención DSA usa top-k 2.048 con 16 cabezas de consulta, 1 cabeza KV, dimensión de cabeza 256, sin codificación posicional (NoPE) y 4 cabezas de indexador de 128 dimensiones. El MoE tiene 512 expertos enrutados (10 activos más 1 compartido, dimensión latente 768, intermedio 4.096, activación ReLU al cuadrado) sobre una anchura oculta de 3.072.

El paquete GGUF lo produce SuperBolt Labs con su técnica SuperBolt Dynamic y Model X-Ray v2: se evalúa la sensibilidad por capa en los 40 bloques GGUF y se asignan cuantificaciones distintas según la fidelidad de cada capa respecto al profesor nativo MXFP4-BF16 GGUF (54,04 GiB). La liberación se condiciona a una puerta de KLD de 0,20 nats en cinco dominios, además de verificar top-1. Los datos exactos de entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada. Los acompañantes de visión y MTP se ofrecen en BF16 nativo (7,91 GiB) y en versión cuantizada compacta.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline conversational, endpoints_compatible).
- Comprensión de imágenes y texto (image-text-to-text), con acompañante mmproj para el proyector de visión.
- Razonamiento y decodificación acelerada mediante multi-token prediction (MTP) con acompañante propio.
- MoE de gran escala con ~7B parámetros activos que reduce el coste por token frente a un denso de 95B.
- Contexto configurado de 1.048.576 tokens, adecuado para documentos muy largos y conversaciones extensas.
- Soporte de despliegue en llama.cpp y en endpoints compatibles.
- Capacidad de ejecución en múltiples niveles de cuantización con fidelidad medida (KLD y top-1) frente al profesor.
- No disponible: confirmación explícita de tool calling, function calling, agentes o multilingüismo en la información proporcionada.

## Casos de uso

- Razonamiento sobre documentos largos: con 1.048.576 tokens de contexto, el modelo puede ingerir libros, expedientes o repositorios completos y responder preguntas con el contexto íntegro en una sola ventana.
- Asistentes visuales: el acompañante mmproj permite procesar imágenes junto a texto en pipelines de image-text-to-text, por ejemplo descripción de capturas o extracción de información de documentos escaneados.
- Inferencia en hardware limitado: los niveles SB-Q2_K_XL y SB-IQ3_XXS, con KLD por debajo de 0,20 nats, permiten ejecutar un modelo de 95B en GPUs o configuraciones que no podrían cargar el BF16 completo.
- Servicios conversacionales multi-turno: la combinación de MoE (~7B activos) y MTP reduce el coste por token, adecuada para chat a largo plazo con contexto extenso.
- Aceleración de generación con decodificación especulativa: el acompañante MTP entrenado para multi-token prediction permite acelerar el decode sin cambiar el modelo principal.
- Evaluación de infraestructura de cuantización: los datos de KLD, top-1 y Pareto permiten elegir el nivel de cuantización según el presupuesto de memoria y la fidelidad exigida.
- Despliegue con llama.cpp en entornos compatibles con endpoints: la etiqueta endpoints_compatible facilita integrarlo en servicios de inferencia API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye curvas de fidelidad (KLD y top-1 en cinco dominios), Pareto KLD vs tamaño de checkpoint, tabla de prefill/decode y aceptación MTP en 7 dominios, y tablas de memoria, pero los valores numéricos de esas gráficas no están disponibles en el extracto proporcionado. Únicamente se conoce el gate de KLD: cuatro niveles por debajo de 0,20 nats y SB-IQ2_M con 0,65650 nats (retenido).

## Requisitos de hardware

- VRAM estimada: depende del nivel; el profesor MXFP4-BF16 GGUF ocupa 54,04 GiB, y los niveles dinámicos reducen ese tamaño progresivamente (SB-Q2_K_XL como el más pequeño, SB-IQ4_XS como el más fiel). La model card incluye tablas de memoria por checkpoint y de capacidad de contexto con Q8_0.
- Acompañantes: mmproj y mtp en BF16 nativo suman 7,91 GiB (versión compacta cuantizada).
- GPUs recomendadas: no disponible en la información proporcionada; el tamaño del repositorio (310,5 GB) recoge todos los niveles GGUF.
- Consumer GPU: no confirmado en la información disponible; los niveles IQ3/IQ2 están orientados a reducir memoria.
- Despliegue: llama.cpp y endpoints compatibles; no se confirma soporte de vLLM, Ollama ni TGI en la información proporcionada.
- Latencia y throughput: la model card menciona mediciones de prefill, decode y aceptación MTP en 7 dominios, pero los valores no están disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview (base) | ~95B totales / ~7B activos | 1.048.576 | mistral-5-ecosystem-open-weight-license | Hugging Face (mistralai) |
| NemoChonk-Nano-95B-A7B-Preview-GGUF (este) | ~95B totales / ~7B activos | 1.048.576 | mistral-5-ecosystem-open-weight-license | Hugging Face, GGUF cuantizado con verificación KLD |
| Otros modelos de ~95B MoE | no disponible | no disponible | no disponible | no disponible |

No hay datos en la información proporcionada para comparar con otras alternativas de la misma categoría en rendimiento o tamaño de peso.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no evaluado en la documentación disponible; conviene usar el nivel más fiel (SB-IQ4_XS) si importa la fidelidad.
- El nivel SB-IQ2_M está retenido por superar el gate de KLD (0,65650 nats), por lo que no existe una variante de 2 bits extremadamente pequeña.
- Idiomas soportados no disponibles; conviene verificar el soporte de castellano antes de usarlo en producción.
- Licencia: mistral-5-ecosystem-open-weight-license, con etiqueta `license: other` y archivo LICENSE.md propio; revisar restricciones comerciales antes de desplegar.
- Visión y MTP requieren los acompañantes mmproj y mtp (7,91 GiB en BF16), lo que añade memoria no contemplada en el tamaño del modelo principal.
- Es una Preview: el nombre del modelo lo indica, por lo que su comportamiento puede cambiar en versiones posteriores.
- No hay confirmación de tool calling, agentes, benchmarks o soporte multilingüe en la información disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/superbolt-labs/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Colección SuperBolt Mistral 5: https://huggingface.co/collections/superbolt-labs/mistral-5-6b2a7b9d11b331504cb464a1
