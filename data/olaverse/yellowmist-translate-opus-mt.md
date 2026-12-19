# olaverse/YellowMIST-Translate-OPUS-MT

## Resumen

YellowMIST-Translate-OPUS-MT es un repositorio de conversiones a ONNX de los modelos de traducción automática OPUS-MT desarrollados por el equipo Helsinki-NLP. El repositorio, publicado por olaverse, no entrena modelos propios: su aportación es empaquetar los modelos Marian originales en formato ONNX int8 para su uso con el SDK `yellowmist` (Python, JavaScript y Rust) en dispositivos locales. Cubre 222 pares de idiomas mediante 240 modelos, con variantes `standard` y `mini` (los modelos tiny de Helsinki-NLP) para pares con dos opciones.

Cada modelo conserva la licencia original de Helsinki-NLP (Apache-2.0 o CC-BY-4.0) y el repositorio documenta la fuente en `translate.json` y en el README. La conversión se validó comprobando que el decodificador ONNX reproduce las puntuaciones del modelo original (diferencia máxima de logit inferior a 1e-3) y que la salida greedy coincide en frases de muestra. El repositorio ocupa 29,6 GB y está pensado para traducción on-device sin dependencia de servicios en la nube.

La relevancia actual reside en la combinación de cobertura lingüística amplia (incluidos pares de bajos recursos) con un formato ligero y portable (ONNX int8) que funciona de forma consistente en cualquier runtime ONNX. No obstante, 125 pares están marcados como opt-in porque sus datos de entrenamiento incluyen JW300, de licencia poco clara.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian), conversión a ONNX |
| Parametros totales | No disponible por modelo individual; el repositorio completo ocupa 29,6 GB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 (con aritmética fp32) |
| Idiomas soportados | 222 pares de idiomas (240 modelos); lista completa no disponible en la información proporcionada |
| Licencia | per-model-apache-2.0-or-cc-by-4.0 (cada modelo conserva la licencia de su fuente) |
| Formato de pesos | ONNX (int8) |

## Arquitectura y entrenamiento

Los modelos subyacentes son Marian, la arquitectura transformer encoder-decoder de Helsinki-NLP para traducción automática neuronal, descrita en Tiedemann y Thottingal (2020) y Tiedemann et al. (2023). El repositorio no entrena modelos: convierte los pesos originales de OPUS-MT a ONNX con cuantización int8 y aritmética fp32, de modo que los resultados numéricos son idénticos en cualquier runtime ONNX.

La validación de la conversión exige que la diferencia máxima de logit entre el decodificador ONNX y el original sea inferior a 1e-3, y que el tokenizador y la salida greedy coincidan en frases de muestra. Los modelos `mini` corresponden a los modelos tiny de Helsinki-NLP, más pequeños y rápidos. Para pares sin modelo directo, el SDK enruta la traducción a través del inglés. El repositorio también incluye la herramienta `yellowmist export-translate` para convertir cualquier modelo Marian propio con el mismo procedimiento y verificación.

## Capacidades

- Traducción automática entre 222 pares de idiomas mediante 240 modelos.
- Variantes `standard` y `mini` para pares con dos modelos, permitiendo elegir entre calidad y velocidad.
- Traducción indirecta a través del inglés cuando no existe modelo directo para un par.
- Ejecución on-device con ONNX Runtime en Python, JavaScript y Rust mediante el SDK `yellowmist`.
- Cuantización int8 con aritmética fp32 para resultados consistentes entre runtimes.
- Conversión de modelos Marian propios con `yellowmist export-translate`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Traducción on-device en aplicaciones móviles o de escritorio: el formato ONNX int8 y el SDK en JavaScript y Rust permiten integrar traducción local sin conexión ni coste por API, usando el par de idiomas adecuado entre los 222 disponibles.
- Traducción de contenido web o documentación en pipelines de CI/CD: la ejecución con ONNX Runtime en Python facilita procesar lotes de textos en servidores sin GPU, eligiendo la variante `mini` cuando la latencia importa.
- Atención al cliente multilingüe en local: el enrutado a través del inglés permite cubrir pares sin modelo directo, aunque la calidad depende del par y del modelo intermedio.
- Traducción de bajos recursos: el repositorio incluye pares como bem_Latn, ceb_Latn o ewe_Latn, útiles para proyectos con idiomas poco representados en modelos comerciales, siempre que se acepten las restricciones de licencia de los pares opt-in.
- Procesamiento de textos en entornos con requisitos de privacidad: al ejecutarse localmente, los datos no salen del dispositivo, lo que encaja en sectores con restricciones de tratamiento de datos.
- Evaluación y comparación de modelos de traducción: los modelos `standard` y `mini` permiten medir el compromiso calidad/velocidad en un mismo par (por ejemplo, eng_Latn a fra_Latn con chrF 69,1 frente a 67,6) antes de decidir el despliegue.

## Benchmarks y rendimiento

Los resultados publicados son chrF con decodificación greedy int8 sobre FLORES-200 devtest (1.012 frases). "–" indica un idioma no cubierto por FLORES.

| Par | Tamaños | chrF | Notas |
|---|---|---|---|
| afr_Latn → eng_Latn | standard | 67,5 | |
| als_Latn → eng_Latn | standard | 60,3 | |
| arb_Arab → eng_Latn | mini, standard | 59,4 / 60,6 | |
| azj_Latn → eng_Latn | standard | 30,1 | |
| ben_Beng → eng_Latn | standard | 45,8 | |
| bul_Cyrl → eng_Latn | standard | 62,0 | |
| cat_Latn → eng_Latn | mini, standard | 67,4 / 57,3 | |
| ces_Latn → eng_Latn | standard | 61,8 | |
| cym_Latn → eng_Latn | standard | 36,7 | |
| dan_Latn → eng_Latn | standard | 68,7 | |
| deu_Latn → eng_Latn | mini, standard | 64,5 / 65,7 | |
| ell_Grek → eng_Latn | mini | 57,8 | |
| eng_Latn → afr_Latn | standard | 62,9 | |
| eng_Latn → arb_Arab | standard | 53,7 | |
| eng_Latn → bul_Cyrl | standard | 58,0 | |
| eng_Latn → ces_Latn | standard | 56,3 | |
| eng_Latn → dan_Latn | standard | 67,8 | |
| eng_Latn → deu_Latn | mini, standard | 61,1 / 62,7 | |
| eng_Latn → fra_Latn | mini, standard | 67,6 / 69,1 | |
| eng_Latn → hin_Deva | standard | 33,7 | |
| eng_Latn → hun_Latn | standard | 55,9 | |

No se han publicado resultados de benchmarks en la información disponible más allá de la tabla chrF parcial mostrada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los modelos Marian de OPUS-MT son pequeños y la cuantización int8 reduce el peso, pero no se detalla el tamaño por modelo.
- GPU recomendadas: no disponible; al ser modelos pequeños, no requieren GPU de gama alta.
- Cabe en GPU de consumo: sí, los modelos Marian estándar y mini son ligeros y caben en GPU de consumo; no se especifican modelos concretos.
- Opciones de despliegue: ONNX Runtime mediante el SDK `yellowmist` (Python, JavaScript, Rust); también es posible usar los modelos ONNX directamente con cualquier runtime compatible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YellowMIST-Translate-OPUS-MT | No disponible por modelo | No disponible | chrF 27,6–69,1 según par (FLORES-200 devtest) | Apache-2.0 o CC-BY-4.0 por modelo | Hugging Face (ONNX) |
| Helsinki-NLP OPUS-MT original | No disponible | No disponible | Base de los chrF anteriores | Apache-2.0 o CC-BY-4.0 | Hugging Face |
| Modelos NMT comerciales (p. ej. APIs de traducción) | No disponible | No disponible | No disponible | Propietaria | Servicios en la nube |

No se dispone de datos suficientes en la información proporcionada para una comparativa numérica con alternativas concretas.

## Limitaciones y advertencias

- 125 pares están marcados como opt-in porque sus tarjetas mencionan JW300 (publicaciones de los Testigos de Jehová, retiradas por derechos de autor); su licencia de datos de entrenamiento es incierta y requieren `allow_opt_in=True`.
- La licencia es por modelo (Apache-2.0 o CC-BY-4.0) y debe verificarse individualmente antes de uso comercial.
- La calidad varía notablemente entre pares: chrF va de 27,6 (eng_Latn → azj_Latn) a 69,1 (eng_Latn → fra_Latn).
- Algunos pares no tienen modelo directo y se traducen a través del inglés, con posible pérdida de calidad.
- No se documentan sesgos conocidos ni tasas de alucinación; al ser modelos NMT, la traducción puede omitir o alterar contenido en textos largos o ambiguos.
- No se especifica la longitud de contexto, lo que limita el procesamiento de documentos extensos.
- El repositorio es una conversión de terceros; los modelos originales son obra de Helsinki-NLP / OPUS-MT.
- No hay descargas ni likes registrados en el momento de la información, lo que dificulta evaluar su adopción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/olaverse/YellowMIST-Translate-OPUS-MT
- Modelos originales Helsinki-NLP OPUS-MT: https://huggingface.co/Helsinki-NLP
- Referencia: Tiedemann & Thottingal (2020), OPUS-MT
- Referencia: Tiedemann et al. (2023)
