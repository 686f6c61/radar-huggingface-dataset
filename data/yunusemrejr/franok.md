# yunusemrejr/Franok

## Resumen

Franok 0.8.0 es un modelo de lenguaje experimental inglés-turco desarrollado por Yunus Emre Vurgun, diseñado para ejecutarse localmente en el navegador o como aplicación de escritorio en Ubuntu. A diferencia de la mayoría de modelos publicados en Hugging Face, no parte de un modelo base preentrenado ni de pesos destilados: la red lingüística se inicializó desde cero y se entrenó con datos propios, incluyendo diálogos escritos por profesores. Esto lo convierte en un caso poco habitual de arquitectura personalizada y entrenamiento íntegro a pequeña escala.

La arquitectura, denominada Echo, combina atención de ventana deslizante, capas Gated DeltaNet (memoria recurrente con estado fijo), un mecanismo de coincidencia exacta de sufijos llamado Echo y una memoria episódica de largo alcance llamada Vault, además de un banco de cuatro adaptadores Multi-LoRA de rango 16. El modelo declara 54.106.292 parámetros en su model card, aunque el recuento real de tensores safetensors en el repositorio asciende a 314.061.312, una discrepancia que conviene tener en cuenta.

Su relevancia actual reside en la propuesta de despliegue: pesos cuantizados de 51 MB (q4) y 71 MB (q8) que caben en cualquier dispositivo y permiten inferencia en WebAssembly dentro del navegador, con licencia MIT. Es un modelo de investigación y experimentación, no un competidor de los LLM convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only autoregresivo con arquitectura personalizada Echo (atención de ventana deslizante + Gated DeltaNet + Echo + Vault + Multi-LoRA) |
| Parametros totales | 54.106.292 según model card; 314.061.312 según tensores safetensors (dato no concordante) |
| Parametros activos | No aplica (no es MoE); el banco Multi-LoRA contiene cuatro adaptadores de rango 16 |
| Longitud de contexto | Ventana deslizante de 1.024 tokens con 16 tokens sink fijos; Echo busca hasta 262.144 posiciones previas; Vault recupera hasta 8 fragmentos (máximo 256 tokens exactos) |
| Tipos de cuantizacion | q4 (51 MB), q8 (71 MB), f32 (207 MB); Plan, Sense y Multi-LoRA siempre en float32 |
| Idiomas soportados | Inglés y turco |
| Licencia | MIT |
| Formato de pesos | safetensors; formatos propios `model.q4`, `model.q8`, `model.f32` con manifiesto JSON (`franok-echo-v3`) |

## Arquitectura y entrenamiento

Franok es un transformer decoder-only de 12 capas con vocabulario byte-level BPE de 16.384 entradas ajustado conjuntamente en inglés y turco (los sufijos turcos se segmentan de forma agresiva, por ejemplo `Evlerimizden` → `Ev · ler · imiz · den`). Cada token se proyecta a 512 dimensiones y pasa por doce capas con SwiGLU de anchura oculta 1.408 y embeddings atados. Las capas alternan tres tipos de memoria: atención de ventana deslizante sobre los últimos 1.024 tokens con GQA (8 cabezas de consulta, 2 de clave/valor de anchura 64), QK-RMSNorm y RoPE, con 16 tokens sink fijos fuera del anillo; capas Gated DeltaNet con cuatro matrices de 128 × 128 y convolución causal de anchura 4; y, en la capa 8, el mecanismo Echo, que busca hasta dos coincidencias exactas de sufijos de uno a cuatro tokens en las últimas 262.144 posiciones y aporta el valor del token siguiente con un slot nulo aprendido. Vault, presente tras las capas de ventana 4, 8 y 12, segmenta la sesión en fragmentos de 32 tokens, guarda un resumen ponderado por saliencia de cada uno y, antes de leer, puntúa todos los fragmentos previos, conserva los ocho mejores y aplica un softmax único sobre un slot nulo, las puntuaciones y los tokens exactos. No usa posiciones rotatorias, lo que según el autor permite generalizar de filas de 4K–8K a contextos mucho mayores.

El entrenamiento parte de inicialización aleatoria, sin modelo base ni destilación. Los datos declarados incluyen FineWeb-Edu, SmolLM-Corpus, Wikipedia, FineMath, Self-OSS-Instruct-SC2, TinyStories (inglés y turco), SmolTalk, Everyday Conversations (inglés y turco), FineWeb2-HQ, varios conjuntos SFT de chat en turco (Marul-SFT-TR, turkish-chat-sft-v3, turkish-chat-max-25k, OpenOrca-tr), SQuAD v2 y parallel-sentences. No se especifican el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO; la model card menciona diálogos escritos por profesores como parte de los datos.

## Capacidades

- Generación de texto autoregresiva en inglés y turco, con tokenización adaptada a la morfología turca.
- Memoria episódica de sesión larga mediante Vault (resúmenes por fragmentos de 32 tokens con recuperación de hasta 8 fragmentos).
- Coincidencia exacta de patrones previos mediante Echo, útil para copia literal y repetición de estructuras.
- Memoria recurrente de estado fijo mediante Gated DeltaNet, que evita el crecimiento del coste por token.
- Adaptación de comportamiento mediante cuatro adaptadores Multi-LoRA de rango 16 incluidos en el modelo.
- Ejecución en navegador vía WebAssembly y como aplicación de escritorio Ubuntu.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Chat local en navegador: el modelo se ejecuta íntegramente en WebAssembly con pesos q4 de 51 MB, sin servidor ni conexión, adecuado para demostraciones educativas y pruebas de arquitecturas personalizadas.
- Aplicación de escritorio offline en Ubuntu: el paquete `.deb` con pesos q8 (71 MB) permite un asistente conversacional básico en inglés y turco sin dependencias de nube.
- Investigación en arquitecturas eficientes: las capas Gated DeltaNet, Echo y Vault son componentes poco comunes que pueden estudiarse de forma aislada para experimentos académicos sobre memoria de largo alcance.
- Prototipado de asistentes en turco: la tokenización por sufijos y los conjuntos SFT turcos lo hacen útil para validar pipelines de datos y evaluación en ese idioma antes de escalar a modelos mayores.
- Pruebas de cuantización extrema: los formatos q4, q8 y f32 con manifiestos SHA-256 permiten verificar reproducibilidad y medir degradación por precisión en un modelo pequeño.
- Docencia y divulgación: al ser entrenado desde cero y con licencia MIT, sirve para explicar el ciclo completo de tokenización, entrenamiento, cuantización y despliegue en un entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en q4 (51 MB de pesos más estados de inferencia), alrededor de 1 GB en q8 y unos 2 GB en f32, considerando overhead de runtime.
- GPU recomendadas: cualquier GPU integrada o dedicada moderna; no requiere A100 ni H100. Funciona en CPU.
- Cabe en cualquier GPU de consumo (RTX 20xx en adelante, e incluso iGPU) y en dispositivos móviles vía WebAssembly.
- Opciones de despliegue: runtime propio del autor en navegador (WebAssembly) y aplicación Ubuntu `.deb`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| Franok 0.8.0 | 54,1 M (card) / 314,1 M (tensores) | Ventana 1.024 + Vault/Echo de largo alcance | MIT | WebAssembly, app Ubuntu | Arquitectura propia, entrenado desde cero, inglés-turco |
| SmolLM2-135M | 135 M | 8.192 tokens | Apache 2.0 | llama.cpp, transformers, ONNX | Transformer estándar, entrenado con datos públicos |
| TinyLlama-1.1B | 1,1 B | 2.048 tokens | Apache 2.0 | llama.cpp, vLLM, TGI | Transformer estándar, solo inglés |
| Qwen2.5-0.5B | 494 M | 32.768 tokens | Apache 2.0 | llama.cpp, vLLM, TGI | Multilingüe amplio, tool calling |

La comparación es orientativa: Franok no compite en rendimiento con estos modelos, sino en filosofía de diseño (entrenamiento desde cero, arquitectura híbrida, despliegue en navegador). No hay datos de benchmarks que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Discrepancia entre los 54,1 M de parámetros declarados en la model card y los 314,1 M de los tensores safetensors; conviene verificar el recuento antes de cualquier uso serio.
- Modelo experimental de muy pequeño tamaño: la calidad de generación será limitada y propensa a incoherencias y alucinaciones, especialmente fuera de los dominios de entrenamiento.
- Ventana de atención efectiva de solo 1.024 tokens; el acceso a contexto largo depende de Vault y Echo, cuyo comportamiento real no está validado con benchmarks públicos.
- Solo inglés y turco; no se documenta cobertura de otros idiomas.
- No se especifican sesgos conocidos, composición exacta del dataset ni procesos de alineación (RLHF/DPO); el riesgo de sesgos heredados de FineWeb y de los conjuntos de chat es plausible pero no cuantificado.
- Licencia MIT para los pesos, lo que permite uso comercial, pero la ausencia de garantías y de evaluación de seguridad desaconseja su uso en producción orientada a usuarios finales.
- Dependencia de un runtime propio y de formatos no estándar (`model.q4`, `model.q8`, `franok-echo-v3`); la integración con herramientas del ecosistema (transformers, llama.cpp) no está disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yunusemrejr/Franok
- Archivos de la release 0.8.0: https://huggingface.co/yunusemrejr/Franok/tree/main/releases/v0.8.0
- Chat en navegador: https://franok.yunusemrevurgun.com/
- Instalador Ubuntu: https://franok.yunusemrevurgun.com/downloads/ubuntu
- Código fuente en GitHub: https://github.com/yunusemrejr/Franok
- Notas de la release 0.8.0: https://github.com/yunusemrejr/Franok/blob/v0.8.0/docs/releases/0.8.0.md
- Releases en GitHub: https://github.com/yunusemrejr/Franok/releases/tag/v0.8.0
- Revisión 0.7.0: https://huggingface.co/yunusemrejr/Franok/tree/v0.7.0
- Revisión 0.6.0: https://huggingface.co/yunusemrejr/Franok/tree/v0.6.0
- Revisión 0.4.0: https://huggingface.co/yunusemrejr/Franok/tree/v0.4.0
- Revisión 0.3.0: https://huggingface.co/yunusemrejr/Franok/tree/v0.3.0
