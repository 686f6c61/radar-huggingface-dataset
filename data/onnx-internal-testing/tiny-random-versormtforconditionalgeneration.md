# onnx-internal-testing/tiny-random-VersorMTForConditionalGeneration

## Resumen

Repositorio de pruebas creado por `onnx-internal-testing` que contiene una versión reducida con pesos aleatorios de VersorMT, un modelo de traducción automática de Software Mansion S.A. El modelo no tiene capacidad real de traducción: su propósito es servir como fixture para los tests unitarios de Transformers.js, donde se valida la carga de grafos ONNX, la tokenización y el pipeline de generación de texto sin depender de un modelo de gran tamaño.

Se distribuye en formato ONNX optimizado para el runtime de Transformers.js (entorno web/navegador y Node.js) y su arquitectura se corresponde con la de un modelo encoder-decoder de tipo transformer para generación condicional, tal y como indica su clase `VersorMTForConditionalGeneration`. Los ficheros de vocabulario, configuración y grafos se han reducido, y los pesos se han sustituido por valores aleatorios, por lo que cualquier salida generada es carente de sentido.

Su relevancia es puramente de ingeniería: permite que las suites de integración de Transformers.js ejecuten pruebas de extremo a extremo en segundos y en CI sin consumir ancho de banda ni recursos de GPU, usando el mismo formato de exportación que los modelos VersorMT reales del proyecto `versorMT-EU10`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (clase `VersorMTForConditionalGeneration`), exportada a ONNX |
| Parametros totales | no disponible (tamaño reducido con pesos aleatorios; repo de 0.0 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo incluye grafos ONNX reducidos; no se detallan variantes cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | Software Mansion AI License (`software-mansion-ai-license`, categoría `other`) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo hereda la topología de VersorMT (base `software-mansion/versorMT-EU10`): un transformer encoder-decoder para generación condicional de texto orientada a traducción automática. Para esta variante de pruebas se han reducido los grafos ONNX, el vocabulario y los ficheros de configuración, y se han sustituido los pesos entrenados por valores aleatorios. No hay, por tanto, entrenamiento real, datos de pretraining, etapas de RLHF o DPO, ni innovaciones técnicas destacables asociadas a esta copia concreta.

El objetivo técnico de la variante es doble: por un lado, comprobar que el pipeline `text-generation` de Transformers.js puede instanciar un modelo `ForConditionalGeneration` exportado a ONNX con un vocabulario y una configuración de dimensiones mínimas; por otro, verificar la compatibilidad de nombres de tensores y operadores del grafo exportado frente a un modelo real de la familia VersorMT.

## Capacidades

- No tiene capacidad real de traducción: los pesos son aleatorios y las salidas son carentes de sentido, tal y como advierte la propia model card.
- Generación de texto condicional (pipeline `text-generation`) con fines de prueba de humo (*smoke test*) de Transformers.js.
- Carga y ejecución de grafos ONNX en la librería `transformers.js`, tanto en navegador como en Node.js.
- Verificación de la tokenización y del vocabulario reducido del modelo base exportado.
- No dispone de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales (visión, audio) documentadas.
- Soporte multilingüe: no disponible; no se declaran idiomas.

## Casos de uso

- Tests unitarios de Transformers.js en CI: se instancia el pipeline `text-generation` con este repositorio para comprobar que la carga de un ONNX encoder-decoder funciona antes de lanzar pruebas más costosas con modelos reales.
- Validación de pipelines en navegador: permite probar la integración de ONNX Runtime Web en entornos reproducibles y con un peso mínimo de descarga.
- Regresión de exportaciones ONNX: si se modifica la herramienta de exportación o el formato de ficheros de configuración, este modelo sirve como fixture estable para detectar incompatibilidades de operadores o de nombres de tensores.
- Desarrollo de plantillas de inferencia: los contribuyentes pueden iterar sobre código de preprocesado y postprocesado (tokenizador, máscaras de atención, parámetros de generación) sin acceder a checkpoints con licencia restrictiva ni a pesos completos.
- Pruebas de cuantización y backends: se puede comprobar la carga de grafos ONNX con distintos execution providers (CPU, WebGPU) en un escenario de baja latencia y tamaño reducido.
- Reproducibilidad de issues: al ser un modelo ligero y de acceso abierto en un repositorio de pruebas, permite adjuntar reproducers verificables en informes de errores de Transformers.js.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El modelo emplea pesos aleatorios, por lo que cualquier métrica de calidad (BLEU, chrF, MMLU, etc.) sería irrelevante.

## Requisitos de hardware

- VRAM estimada: mínima (por debajo de 1 GB en la práctica); el tamaño del repo es 0.0 GB y los pesos son aleatorios y reducidos.
- GPU recomendadas: no aplica; el modelo cabe en cualquier CPU, GPU integrada o GPU consumer como una RTX 4090, RTX 3060 o incluso entornos sin GPU.
- Cabe en GPUs de consumo: sí, en prácticamente cualquier dispositivo, incluyendo navegadores con WebGPU o ejecución puramente en CPU.
- Opciones de despliegue: Transformers.js (principal, vía ONNX Runtime Web / Node), y en general cualquier runtime compatible con ONNX (ONNX Runtime, ONNX Runtime WebGPU).
- Latencia y throughput: no hay cifras publicadas; al tratarse de un modelo de pruebas, la latencia esperable es del orden de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `onnx-internal-testing/tiny-random-VersorMTForConditionalGeneration` | reducido (no disponible) | no disponible | Sin capacidad útil (pesos aleatorios) | Software Mansion AI License | Hugging Face (repo de pruebas) |
| `software-mansion/versorMT-EU10` (modelo base) | no disponible | no disponible | No disponible en la información proporcionada | Software Mansion AI License | Hugging Face |
| Otros `onnx-internal-testing/tiny-random-*` | reducidos | no disponibles | Sin capacidad útil | Variable según el autor del export | Hugging Face |

No se dispone de datos suficientes para comparar métricas cuantitativas con alternativas reales de traducción automática.

## Limitaciones y advertencias

- Los pesos son aleatorios y las salidas carecen de sentido; no debe emplearse para ninguna tarea real de traducción o generación.
- No está soportado ni respaldado por Software Mansion S.A.; cualquier aviso legal o de uso debe referirse al proyecto `versorMT-EU10` original.
- La licencia Software Mansion AI License se aplica igualmente por derivación del modelo base; conviene revisar el fichero LICENSE antes de reutilizar o redistribuir el artefacto.
- No hay información declarada sobre idiomas soportados, sesgos o datos de entrenamiento.
- No está pensado para entornos de producción: cualquier uso en aplicaciones reales derivaría en resultados incorrectos y en confusión con el modelo original.
- La reducción del vocabulario y de la configuración puede provocar que las pruebas no cubran casos límite del modelo completo (tamaños de secuencia largos, idiomas no latinos, etc.).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/onnx-internal-testing/tiny-random-VersorMTForConditionalGeneration
- Modelo base: https://huggingface.co/software-mansion/versorMT-EU10
- Software Mansion AI: https://ai.swmansion.com
- Repositorio de Transformers.js: https://github.com/huggingface/transformers.js
