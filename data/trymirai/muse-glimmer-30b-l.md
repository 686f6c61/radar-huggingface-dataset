# trymirai/Muse-Glimmer-30B-L

## Resumen

Muse-Glimmer-30B-L es una cuantización de 8 bits del modelo base meta-models/Muse-Glimmer-30B, publicada por trymirai (Mirai Labs) bajo el identificador `trymirai/Muse-Glimmer-30B-L`. No es un modelo entrenado desde cero, sino un checkpoint cuantizado mediante quantización post-entrenamiento diseñado específicamente para inferencia local eficiente en Apple silicon a través de la librería `uzu` y la CLI de Mirai.

El checkpoint contiene 28.295.168.512 parámetros en un repositorio de 152,7 GB y se distribuye con licencia Apache 2.0, heredada del modelo original. Su interés radica en la combinación de cuantización de 8 bits simétrica con transformadas de Hadamard aleatorias en bloques que reducen los valores atípicos de activaciones y pesos, y en la inclusión de un subdirectorio `speculator/` con un modelo borrador DFlash y un modelo Weaver de una capa para decodificación especulativa.

El modelo está orientado a generación de texto y su ecosistema de ejecución está restringido a Apple silicon en el momento de la publicación (diciembre de 2026). Para detalles de arquitectura, entrenamiento y evaluación del modelo base, la model card remite a la ficha de meta-models/Muse-Glimmer-30B.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (heredada de meta-models/Muse-Glimmer-30B) |
| Parámetros totales | 28.295.168.512 |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 8-bit simétrico entero, escalas bfloat16, group size 64, post-training quantization |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `uzu`); repo de 152,7 GB |

Datos adicionales relevantes: el checkpoint emplea transformadas de Hadamard aleatorias de bloque diagonal con tamaño de bloque 32 para atenuar valores atípicos. Incluye artefactos de decodificación especulativa en `speculator/`: un draft model DFlash y un modelo Weaver de una capa que construye el árbol de tokens candidatos.

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde al modelo original meta-models/Muse-Glimmer-30B, cuyos detalles completos no aparecen en la información disponible; esta ficha solo describe la transformación de quantización aplicada por Mirai Labs. El método es una quantización post-entrenamiento de 8 bits simétrica con escalas en bfloat16 y tamaño de grupo 64, reforzada con transformadas de Hadamard aleatorias de bloque diagonal (bloque de 32) para reducir los valores atípicos tanto en activaciones como en pesos. En las evaluaciones internas de divergencia KL de Mirai, el checkpoint se declara comparable a la variante GGUF `UD-Q8_K_XL` de Unsloth para el mismo modelo base.

La mezcla de datos empleada en la evaluación de KL se compone de un 45 % de datos públicos agénticos, un 30 % de datos públicos de SFT y contexto largo, y un 25 % de datos privados de conversación. El repo añade, además de los pesos cuantizados, un modelo borrador DFlash y un modelo Weaver de una capa para decodificación especulativa basada en árbol de candidatos, lo que busca acelerar la generación en silicio Apple. No se ha publicado información sobre RLHF, DPO u otros métodos de alineación en la información disponible.

## Capacidades

- Generación de texto: pipeline declarado `text-generation`.
- Inferencia local optimizada para Apple silicon mediante la librería `uzu` y la CLI `mirai` (instalable con Homebrew).
- Decodificación especulativa: soporte de borrador DFlash y árbol de tokens candidatos mediante el modelo Weaver incluido en `speculator/`.
- Cuantización de baja degradación: el autor reporta estar en la frontera de Pareto tamaño-KL según sus evaluaciones internas.
- Capacidades de razonamiento, código, matemáticas, visión, tool calling, agentes o multilingüismo: no disponible en la información proporcionada (dependen del modelo base y deben consultarse en su ficha).

## Casos de uso

- Ejecución local en portátiles y equipos de sobremesa con Apple silicon: instalar `mirai` vía Homebrew y lanzar el modelo con `mirai --model trymirai/Muse-Glimmer-30B-L` permite generar texto sin enviar datos a la nube, lo que es adecuado para datos confidenciales.
- Aceleración de inferencia con decodificación especulativa: el modelo Weaver de una capa y el borrador DFlash en `speculator/` permiten construir árboles de candidatos y reducir la latencia por token, útil en aplicaciones interactivas.
- Prototipado de aplicaciones de chat y asistentes de texto en macOS: el formato 8-bit y la CLI reducen la barrera de entrada para desarrolladores que quieren evaluar un modelo de ~28 mil millones de parámetros localmente.
- Evaluación de la relación entre tamaño de checkpoint y fidelidad de quantización: el check figura en la frontera tamaño-KL declarada por Mirai, por lo que es útil como referencia en estudios de trade-off de compresión.
- Uso en investigación sobre quantización post-entrenamiento: el método (Hadamard de bloque + 8 bits con group size 64) es reproducible y sirve de línea base para experimentos con transformadas ortogonales.
- Despliegue dentro del stack `uzu`: proyectos que ya usen esta librería pueden integrar el checkpoint sin cambios de código, aprovechando el soporte nativo de cuantización y speculator.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor menciona evaluaciones internas de KL (divergencia de Kullback-Leibler) frente al tamaño del checkpoint, con una gráfica `kl-vs-size.svg` y una afirmación de paridad con `unsloth/Muse-Glimmer-30B-GGUF/UD-Q8_K_XL`, pero no se incluyen cifras numéricas de MMLU, HumanEval, GSM8K u otros benchmarks.

## Requisitos de hardware

- VRAM estimada: no disponible. El repo ocupa 152,7 GB en disco para 28.295.168.512 parámetros en 8 bits; la huella efectiva en memoria durante la inferencia depende de la implementación de `uzu` y no se ha publicado.
- GPU recomendadas: no aplicable en la información disponible. El soporte oficial es exclusivamente para Apple silicon; no se documenta soporte CUDA, ROCm ni Vulkan.
- ¿Cabe en GPU consumer? No disponible. El autor no publica requisitos de memoria unificada para modelos concretos de Apple (M1/M2/M3/M4). Por el tamaño del repo (152,7 GB) conviene prever equipos Apple con memoria unificada amplia o almacenamiento NVMe suficiente; no se confirmó ninguna cifra.
- Opciones de despliegue: `mirai` CLI (`brew install mirai`) y librería `uzu` sobre Apple silicon. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI; el equivalente GGUF ha de buscarse en las variantes de Unsloth del mismo modelo base.
- Latencia y throughput: no disponibles. La model card indica que la decodificación especulativa está soportada (DFlash + Weaver), pero no aporta cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Plataforma |
|---|---|---|---|---|---|
| trymirai/Muse-Glimmer-30B-L | 28,3 mil millones (8 bits) | No disponible | safetensors (`uzu`) | Apache 2.0 | Apple silicon |
| meta-models/Muse-Glimmer-30B | No disponible | No disponible | original | Apache 2.0 | General |
| unsloth/Muse-Glimmer-30B-GGUF (UD-Q8_K_XL) | 28 mil millones aprox. | No disponible | GGUF | Apache 2.0 (heredada) | Multiplataforma |

La comparativa se limita a variantes del mismo modelo base: el checkpoint original de meta-models (mayor tamaño y sin cuantizar), la cuantización GGUF de Unsloth (equivalente en calidad según el autor, multiplataforma) y esta variante de Mirai (nativa para Apple silicon con `uzu` y decodificación especulativa). El autor solo aporta una comparación cualitativa de frontera tamaño-KL, sin números de benchmarks. No se dispone de datos de modelos comparables de otros desarrolladores.

## Limitaciones y advertencias

- La model card no documenta sesgos, riesgos de alucinación ni limitaciones de idioma; el comportamiento en estos aspectos depende del modelo base y debe revisarse en su ficha.
- Idiomas soportados: no documentados. No asumir cobertura multilingüe sin verificación.
- Contexto: longitud máxima no disponible.
- Restricción de plataforma: el autor indica que solo se admite inferencia en Apple silicon con `uzu`. Quien necesite CUDA, ROCm o Linux deberá recurrir a la variante GGUF de Unsloth u otras alternativas.
- Tamaño del repo (152,7 GB): requiere almacenamiento NVMe amplio y, previsiblemente, mucha memoria unificada en Apple silicon; no hay cifras oficiales de requisitos mínimos.
- Calidad de quantización: la afirmación de equivalencia con UD-Q8_K_XL proviene de evaluaciones internas de KL del autor; no se aportan resultados de benchmarks estándar independientes.
- Licencia: Apache 2.0, heredada de meta-models/Muse-Glimmer-30B; el `license_link` apunta al fichero LICENSE del modelo base. En reproducción y redistribución, cumplir con atribución y avisos.
- Decodificación especulativa: `speculator/` requiere una implementación compatible (Weaver + DFlash); el uso fuera de `uzu` no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/trymirai/Muse-Glimmer-30B-L
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Model card del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B/blob/main/README.md
- Licencia del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B/blob/main/LICENSE
- Variante GGUF comparable (Unsloth): https://huggingface.co/unsloth/Muse-Glimmer-30B-GGUF/blob/main/Muse-Glimmer-30B-UD-Q8_K_XL.gguf
- Documentación de `uzu` para ejecutar el modelo: https://github.com/trymirai/uzu/blob/how-to/docs/how-to-run-uzu.md
- Página del modelo en Mirai: https://trymirai.com/local-models/meta-muse-glimmer-30b-mirai-mirai-l-8
- Blog de quantización de Mirai: https://trymirai.com/blog/quantization
