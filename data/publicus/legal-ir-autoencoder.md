# Publicus/legal-ir-autoencoder

## Resumen

`legal-ir-autoencoder` es un checkpoint experimental de 384 dimensiones publicado por Publicus dentro de un proyecto de compilación simbólica para dominios legales y de seguridad. No es un modelo de lenguaje generativo: es un autoencoder que opera sobre embeddings de 384 dimensiones producidos por `thenlper/gte-small` (commit `17e1f347d17fe144873b1201da91788898c639cd`) y devuelve fragmentos tipados locales, no programas verificados ni documentos nativos. El paquete se distribuye como artefacto de desarrollo opcional y explícitamente no constituye el compilador simbólico por defecto del proyecto.

El interés del artefacto es metodológico más que de rendimiento: documenta con hashes inmutables la procedencia de los pesos heredados, los manifiestos de entrenamiento y la validación medida, y separa con claridad las cabezas Legal, Security, Intent y UI/UX. Cada cabeza nativa se entrenó con 12 filas de entrenamiento y 2 de ajuste, 500 épocas y 1000 actualizaciones del optimizador, seleccionando por pérdida de ajuste. No se declara ninguna métrica de precisión sobre un conjunto held-out nuevo.

La relevancia práctica es limitada y muy acotada: sirve como pieza de investigación reproducible para quien quiera auditar el pipeline de embeddings a fragmentos tipados, no como componente listo para producción. Todas las banderas de cualificación, admisión y autoridad de prueba permanecen en falso, y no existe fallback a ningún LLM o proveedor externo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Autoencoder sobre embeddings de 384 dimensiones (entrada `thenlper/gte-small`), con cabezas separadas Legal, Security, Intent y UI/UX |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens de entrada como máximo; se rechazan entradas superiores sin truncar |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no se concede nueva licencia sobre los pesos heredados; el código de runtime conserva AGPL-3.0 y la exportación de fixtures nueva declara Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un autoencoder que consume vectores de 384 dimensiones generados por el encoder `thenlper/gte-small` y produce fragmentos tipados locales. Las cabezas Security, Intent y UI/UX heredan todos los tensores no léxicos compatibles de una cabeza Legal 384D ya entrenada; las filas léxicas nuevas se inicializan con las medias de filas del padre entrenado, de modo que no quedan parámetros aleatorios en su estado transferido inicial. La cabeza Legal conserva su núcleo disperso propio y una cabeza de fórmulas aprendida con características derivadas del parser.

El entrenamiento de cada cabeza nativa usó 12 filas de entrenamiento y 2 de ajuste, 500 épocas y 1000 actualizaciones del optimizador, con selección basada únicamente en la pérdida de ajuste. Los checkpoints no se entrenaron sobre los corpus completos CVEFixes ni SkillCenter, y el experimento separado de familias estructurales (rutas 15/9/8/6) no mide este decodificador de 384D ni constituye su pérdida de entrenamiento o cobertura. Las ablaciones de pesos y condicionamiento demuestran dependencia numérica, no significado correcto. El runtime exige que la implementación instalada de `ipfs_datasets_py` coincida con los hashes de origen del checkpoint y rechaza fuentes incompatibles; no se ejecuta Python suministrado por el repositorio durante la descarga.

## Capacidades

- Codificación y reconstrucción de fragmentos tipados locales a partir de embeddings de 384 dimensiones.
- Producción de fragmentos de operador de seguridad, que requieren su programa contenedor y contexto de referencia de código fuente.
- Cabeza Legal con núcleo disperso y cabeza de fórmulas aprendida con características del parser.
- Cabeza Intent y cabeza UI/UX derivadas por transferencia de la cabeza Legal.
- Inferencia desde texto mediante `model.infer_texts`, con una instantánea verificada de `gte-small` y rechazo de entradas de más de 512 tokens.
- Inferencia desde vectores precalculados mediante `model.infer`.
- Sin capacidad de tool calling, sin razonamiento multi-paso, sin modo de pensamiento, sin visión ni audio y sin generación de lenguaje natural.
- Sin fallback a LLM ni a proveedor externo.

## Casos de uso

- Auditoría de reproducibilidad de checkpoints: el manifiesto con SHA256 `34794ea4bbf128678eafdd8ba1862b58c8d0bf36b8ae83e20de75abf57e9debc` y la revisión inmutable `releases/20261002-384-development-v1/` permiten reproducir la inferencia en frío y verificar que los hashes de origen coinciden.
- Investigación sobre transferencia de cabezas: las cabezas Security, Intent y UI/UX heredan tensores no léxicos de la cabeza Legal, lo que permite estudiar cómo se comporta la transferencia con tan solo 12 filas de entrenamiento por cabeza.
- Evaluación de pipelines de embeddings legales: sirve para probar la integración entre `thenlper/gte-small` y un decodificador que devuelve fragmentos tipados, verificando el rechazo de entradas de más de 512 tokens.
- Pruebas de compatibilidad de dependencias: el runtime rechaza implementaciones de `ipfs_datasets_py` cuyos hashes no coinciden con los del checkpoint, lo que resulta útil para validar entornos de despliegue cerrados y offline.
- Estudio de esquemas JSON tipados: la release `structured_native_v3` emplea un esquema JSON tipado fijo y un vocabulario escalar aprendido, y distingue entre reconstrucción cruda, normalización AST híbrida y compilación.
- Docencia y divulgación sobre compiladores simbólicos híbridos: el artefacto ilustra de forma concreta la separación entre reconstrucción, normalización y compilación, y por qué una salida tipada local no equivale a un programa verificado.
- Reproducción de la cabeza Legal original: la release `legal-source-binding-v2` conserva sin cambios la cabeza entrenada, el optimizador, el binding de origen y el núcleo, tras replicar las 32 entradas de entrenamiento y las 8 de ajuste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se formula ninguna afirmación de precisión sobre un conjunto held-out nuevo para este paquete, y que la replicación de las 32 entradas de entrenamiento y las 8 de ajuste solo confirma coincidencia con los manifiestos históricos retenidos, no capacidad de generalización.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 3,5 GB, pero ese tamaño incluye pesos, manifiestos y evidencias; la model card no desglosa el tamaño de los tensores del autoencoder.
- GPU recomendadas: no disponible. El runtime es una implementación de Python sobre `ipfs_datasets_py` y la model card no especifica aceleración por GPU.
- Encoder de embeddings: se requiere una instantánea verificada local de `thenlper/gte-small` en el commit `17e1f347d17fe144873b1201da91788898c639cd`; los pesos del encoder no se incluyen en el paquete.
- Cabe en GPU de consumo: no disponible, al no publicarse el tamaño efectivo de los pesos del decodificador.
- Opciones de despliegue: la vía documentada es la API `ipfs_datasets_py.logic.legal_ir.open_autoencoder`, que fija un commit completo del Hub y su SHA256 desde el catálogo de la biblioteca. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, coherente con que no es un modelo generativo.
- Latencia y throughput: no disponibles. La model card solo menciona verificación de replay numérico en frío y offline, sin cifras de rendimiento.

## Comparativa con modelos similares

No disponible. La información proporcionada no identifica modelos comparables de la misma categoría (autoencoders sobre embeddings para compilación simbólica legal), y las diferencias de naturaleza frente a modelos de lenguaje generativo harían engañosa cualquier tabla de parámetros o contexto.

## Limitaciones y advertencias

- No es el compilador simbólico por defecto del proyecto, no es un formalizador verificado y no es una política de reparación de seguridad; todas las banderas de cualificación, admisión y autoridad de prueba permanecen en falso.
- No se formula ninguna afirmación de precisión sobre datos held-out nuevos; la validación se limita a la coincidencia con manifiestos históricos retenidos.
- Las ablaciones de pesos y condicionamiento demuestran dependencia numérica, no significado correcto de las salidas.
- Las salidas son fragmentos tipados locales, no programas completos verificados ni documentos nativos; los fragmentos de operador de seguridad siguen necesitando su programa contenedor y el contexto de referencia de código fuente.
- El modelo no se entrenó sobre los corpus completos CVEFixes ni SkillCenter, y el experimento de familias estructurales (rutas 15/9/8/6) no mide este decodificador de 384D.
- Límite estricto de 512 tokens de entrada, con rechazo sin truncamiento de entradas superiores.
- El encoder `gte-small` no se incluye: la inferencia desde texto exige activos locales verificados del encoder, lo que añade una dependencia externa al despliegue.
- La implementación de `ipfs_datasets_py` debe coincidir con los hashes de origen del checkpoint; las fuentes incompatibles se rechazan y el runtime no está confirmado en ninguna release de PyPI, solo en el checkout del espacio de trabajo correspondiente.
- Licencia ambigua para uso comercial: no se concede nueva licencia sobre los pesos heredados, el código de runtime conserva AGPL-3.0 y la exportación de fixtures nueva declara Apache-2.0; la model card advierte que la licencia de un corpus no debe asumirse como licencia de los pesos.
- Riesgo de alucinación y sesgos: no disponible; la model card no documenta evaluación de sesgos ni comportamiento ante entradas fuera de distribución.
- Idiomas soportados: no disponible, lo que impide garantizar cobertura multilingüe.
- El artefacto es de desarrollo y opt-in; no debe integrarse en flujos de producción con expectativas de corrección formal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Publicus/legal-ir-autoencoder
- Release `structured_native_v3`: https://huggingface.co/Publicus/legal-ir-autoencoder/tree/249b2267b0115743320822af069de58790528e29/releases/20261001-structured-native-v3-experimental
- Release `legal-source-binding-v2`: https://huggingface.co/Publicus/legal-ir-autoencoder/tree/51522f1e1594a790facfa87d4c57cf932e53a824/releases/20261001-legal-source-binding-v2
- Código de runtime y descriptores de release: https://github.com/endomorphosis/ipfs_datasets_py/blob/f4e28be225455add0f29259fa6ecf238d23c6316/docs/autoencoders/experimental_structured_checkpoints.md
- Encoder `thenlper/gte-small` (commit referenciado): https://huggingface.co/thenlper/gte-small/tree/17e1f347d17fe144873b1201da91788898c639cd
