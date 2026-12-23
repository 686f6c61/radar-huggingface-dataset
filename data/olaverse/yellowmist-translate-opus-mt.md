# olaverse/YellowMIST-Translate-OPUS-MT

## Resumen

YellowMIST-Translate-OPUS-MT es un repositorio de conversiones a ONNX de los modelos de traducción automática Helsinki-NLP OPUS-MT, publicadas por el usuario olaverse para su uso con el SDK `yellowmist` (Python, JavaScript y Rust). No se trata de modelos entrenados desde cero, sino de pesos Marian originales convertidos a formato ONNX con cuantización int8, pensados para inferencia en dispositivo (on-device) y despliegue ligero sin necesidad de frameworks de deep learning pesados.

El repositorio agrupa 368 modelos que cubren 535 pares de idiomas, con variantes `standard` (modelo por defecto) y `mini` (los modelos tiny de Helsinki-NLP, más pequeños y rápidos) cuando existen ambas. Los pesos están cuantizados a int8 con aritmética fp32, de modo que los resultados numéricos son idénticos en cualquier runtime de ONNX Runtime. La verificación de conversión exige que el decodificador ONNX reproduzca las puntuaciones del modelo original (diferencia máxima de logits inferior a 1e-3) y que el tokenizador y la salida greedy coincidan en frases de muestra.

El repositorio tiene un tamaño de 50,9 GB y una licencia por modelo: Apache-2.0 o CC-BY-4.0 según el modelo de origen. Incluye 238 pares marcados como opt-in (pares cuyo model card menciona JW300, pares con chrF inferior a 35 en FLORES-200 o pares sin texto de evaluación disponible), que solo se usan si se solicita explícitamente con `allow_opt_in=True`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer seq2seq Marian (conversión ONNX de Helsinki-NLP OPUS-MT) |
| Parametros totales | no disponible (varía por modelo; los modelos tiny son más pequeños que los standard) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (aritmética fp32) |
| Idiomas soportados | 535 pares de idiomas (368 modelos); lista completa en la model card |
| Licencia | per-model-apache-2.0-or-cc-by-4.0 (Apache-2.0 o CC-BY-4.0 según el modelo de origen) |
| Formato de pesos | ONNX (librería onnxruntime) |

## Arquitectura y entrenamiento

Cada modelo es una conversión a ONNX de un modelo Marian de traducción de Helsinki-NLP/OPUS-MT. La arquitectura subyacente es un transformer encoder-decoder seq2seq con tokenización SentencePiece, propio de la familia Marian. No se ha realizado entrenamiento adicional: el repositorio solo convierte los pesos originales (Tiedemann & Thottingal, 2020; Tiedemann et al., 2023) a ONNX con cuantización int8.

La conversión se valida comprobando que el decodificador ONNX reproduce las puntuaciones del modelo original (diferencia máxima de logits inferior a 1e-3) y que el tokenizador y la salida greedy coinciden en frases de muestra. El repositorio también incluye la herramienta `yellowmist export-translate` para convertir cualquier modelo Marian con el mismo procedimiento, verificándolo contra el original antes de guardarlo.

## Capacidades

- Traducción automática entre 535 pares de idiomas mediante 368 modelos Marian convertidos a ONNX.
- Variantes `standard` y `mini` (modelos tiny de Helsinki-NLP) para pares que disponen de ambas, permitiendo elegir entre calidad y velocidad.
- Traducción directa cuando existe modelo para el par, y traducción pivotada a través del inglés cuando no existe modelo directo (por ejemplo, `fra_Latn` a `deu_Latn`).
- Ejecución en dispositivo mediante ONNX Runtime con pesos int8 y aritmética fp32, con resultados numéricos idénticos entre runtimes.
- SDK multi-lenguaje: Python, JavaScript y Rust (`pip install yellowmist`).
- Soporte para modelos propios convertidos con `yellowmist export-translate`.
- Control de pares opt-in mediante el parámetro `allow_opt_in=True`.

## Casos de uso

- Traducción en dispositivo en aplicaciones móviles o de escritorio: al estar en ONNX int8 y ejecutarse con ONNX Runtime, los modelos pueden integrarse en apps sin dependencias de PyTorch, traduciendo texto localmente sin enviar datos a la nube.
- Traducción de contenido web o documentación en pipelines de backend: el SDK en JavaScript y Rust permite desplegar traducción en servidores ligeros o funciones edge con latencia baja.
- Traducción multilingüe de atención al cliente: con 535 pares de idiomas, se pueden cubrir consultas en muchos idiomas usando el pivote por inglés cuando no hay modelo directo.
- Procesamiento de datos multilingües en investigación: traducción por lotes de corpus para análisis comparativo o generación de datasets paralelos, con la ventaja de que los pesos int8 producen resultados reproducibles entre runtimes.
- Integración en herramientas de edición o productividad: traducción de fragmentos de texto en editores, correos o documentos mediante el SDK en Python o JavaScript.
- Traducción de contenidos para comunidades con idiomas de bajos recursos: el repositorio cubre lenguas como `bam_Latn`, `bem_Latn`, `efi_Latn` o `crh_Latn`, aunque con calidad variable y algunas en modo opt-in.
- Conversión de modelos Marian propios: equipos que entrenen o ajusten un modelo Marian pueden usar `yellowmist export-translate` para llevarlo a ONNX con verificación automática contra el original.

## Benchmarks y rendimiento

La model card proporciona puntuaciones chrF de decodificación greedy en int8 sobre FLORES-200 devtest (1.012 frases). Se muestran algunos ejemplos representativos:

| Origen | Destino | Tamaños | chrF | Notas |
|---|---|---|---|---|
| afr_Latn | eng_Latn | standard | 67.5 | |
| arb_Arab | eng_Latn | mini, standard | 59.4 / 60.6 | |
| cat_Latn | eng_Latn | mini, standard | 67.4 / 57.3 | |
| dan_Latn | eng_Latn | standard | 68.7 | |
| deu_Latn | eng_Latn | mini, standard | 64.5 / 65.7 | |
| bul_Cyrl | eng_Latn | standard | 62.0 | |
| ben_Beng | eng_Latn | standard | 45.8 | |
| deu_Latn | zho_Hans | standard | 16.1 | opt-in |
| deu_Latn | arb_Latn | standard | 1.6 | opt-in |
| arb_Arab | pol_Latn | standard | 18.9 | opt-in |
| bod_Tibt | eng_Latn | standard | 19.0 | opt-in |

El guion "–" indica un idioma no cubierto por FLORES-200. Los pares con chrF inferior a 35 se marcan como opt-in. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que se trata de modelos de traducción.

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada; depende del modelo concreto. Los modelos Marian OPUS-MT estándar son pequeños (del orden de decenas de millones de parámetros) y los tiny aún menores, por lo que la inferencia cabe holgadamente en memoria de CPU o GPU modesta.
- GPU recomendadas: no se especifican; al ser modelos ONNX int8 de tamaño reducido, no requieren GPU de gama alta. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es más que suficiente, y en muchos casos la CPU es viable.
- Cabe en GPU consumer: sí, con amplio margen, dado el tamaño reducido de los modelos Marian y la cuantización int8.
- Opciones de despliegue: ONNX Runtime (librería declarada), SDK `yellowmist` en Python, JavaScript y Rust. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| YellowMIST-Translate-OPUS-MT | Conversión ONNX de OPUS-MT | 535 pares (368 modelos) | Apache-2.0 o CC-BY-4.0 por modelo | ONNX int8 | Enfoque on-device, SDK multi-lenguaje |
| Helsinki-NLP OPUS-MT (original) | Modelos Marian | Mismos pares | Apache-2.0 o CC-BY-4.0 | PyTorch/safetensors | Modelos de origen; requieren framework de DL |
| NLLB-200 (Meta) | Modelo multilingüe único | 200 idiomas | CC-BY-NC 4.0 | PyTorch | Modelo único grande; licencia no comercial |
| M2M-100 (Meta) | Modelo multilingüe único | 100 idiomas | MIT | PyTorch | Modelo único; no orientado a on-device |

No se dispone de datos de benchmarks comparativos directos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Los modelos son conversiones, no entrenamientos nuevos: la calidad depende enteramente de los modelos OPUS-MT originales de Helsinki-NLP.
- 238 pares están marcados como opt-in: incluyen pares cuyo model card menciona JW300 (publicaciones de los Testigos de Jehová, retiradas por derechos de autor y con licencia de datos de entrenamiento poco clara), pares con chrF inferior a 35 en FLORES-200 y pares sin texto de evaluación disponible.
- Algunos pares presentan calidad muy baja, como `deu_Latn` a `arb_Latn` con chrF 1.6 o `deu_Latn` a `zho_Hans` con chrF 16.1.
- La licencia es por modelo (Apache-2.0 o CC-BY-4.0), por lo que el uso comercial debe verificarse modelo a modelo; cada carpeta conserva la licencia del original y nombra su fuente en `translate.json` y `README.md`.
- No hay información sobre sesgos, riesgo de alucinación o limitaciones de contexto más allá de lo indicado; al ser modelos de traducción, el riesgo de alucinación se manifiesta como traducciones incorrectas o inventadas en pares de baja calidad.
- No se especifican los idiomas soportados de forma agregada ni la longitud de contexto en la información disponible.
- El tamaño del repositorio (50,9 GB) implica que descargar el conjunto completo es costoso; conviene descargar solo los modelos necesarios.

## Enlaces

- Hugging Face: https://huggingface.co/olaverse/YellowMIST-Translate-OPUS-MT
- Helsinki-NLP OPUS-MT: https://huggingface.co/Helsinki-NLP
- Referencia Tiedemann & Thottingal, 2020 (OPUS-MT) y Tiedemann et al., 2023, citadas en la model card; no se proporcionan URLs directas en la información disponible.
