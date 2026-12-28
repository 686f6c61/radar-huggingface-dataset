# RHerAle/Centimo-BitNet-1.58b-2B-ES-Receipts-v2.0

## Resumen

Centimo-BitNet-1.58b-2B-ES-Receipts v2.0 es un ajuste fino (fine-tune) del modelo ternario `microsoft/bitnet-b1.58-2B-4T-bf16` orientado específicamente al parseo y clasificación de líneas de ticket de compra en España. Lo desarrolla Ricardo Heredia Alessandrello (Barcelona) y lo publica bajo el identificador `RHerAle/Centimo-BitNet-1.58b-2B-ES-Receipts-v2.0` en Hugging Face. La tarea que resuelve es acotada: recibe líneas de ticket en formato `0:TEXT` y devuelve un JSON compacto de una sola línea con el nombre normalizado y una categoría de 15 clases (más `-1` para pies de pago como TARJETA, TOTAL o IVA), descartando además las líneas que no son artículos.

El modelo tiene 2.412.820.480 parámetros y se distribuye en formato GGUF con cuantización ternaria `TQ2_0` (2,0625 bits por peso en las 210 capas ternarias, 2,71 bpw contando los embeddings `Q6_K`), lo que reduce el archivo a 816,24 MB. Es relevante ahora porque demuestra que un modelo de 2B con pesos ternarios, ajustado con una LoRA ternaria de solo 150 pasos (`SN-TLoRA`, `r=32`, `alpha=64`), puede ejecutarse en un móvil de gama baja (se cita un Redmi Note 5 con 3 GB de memoria) para una tarea de negocio concreta, con licencia MIT y sin datos reales de usuarios en el entrenamiento.

Hay una advertencia crítica de ejecución: el GGUF declara `bitnet.hidden_activation = "relu2"` en la cabecera, pero las compilaciones de `llama.cpp` sin soporte para esa clave ejecutan `SiLU` en silencio, corrompiendo las salidas sin lanzar error. El autor exige aplicar el parche `llama_cpp_bitnet_2b4t.patch` antes de usarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BitNet ternario (pesos `TQ2_0`, activación `ReLU^2`), ajuste fino con SN-TLoRA sobre `microsoft/bitnet-b1.58-2B-4T-bf16` |
| Parametros totales | 2.412.820.480 (2,41 B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (el ejemplo de `llama-server` usa `-c 2048`) |
| Tipos de cuantizacion | `TQ2_0` ternario (2,0625 bpw en 210 tensores ternarios) + `Q6_K` en los embeddings del tokenizador (2,71 bpw en el archivo completo) |
| Idiomas soportados | `es` (español) |
| Licencia | MIT |
| Formato de pesos | GGUF (816,24 MB) |

## Arquitectura y entrenamiento

El modelo parte de `microsoft/bitnet-b1.58-2B-4T-bf16`, un transformer con pesos ternarios (valores en {-1, 0, +1}) y activación `ReLU^2`. Sobre esa base se aplicó una LoRA ternaria denominada `SN-TLoRA` (Scale-Normalized Ternary LoRA) con rango `r=32`, `alpha=64`, configurada en 210 capas lineales y con tasa de aprendizaje `lr=1.2e-3`, junto con un procedimiento de cristalización suave con límites (`beta` de 0,65 a 1,00) durante 150 pasos con semilla canónica 42. El resultado son un 42,21 % de pesos ternarios a cero y un 2,91 % de trits cambiados respecto al base.

Los datos de entrenamiento son exclusivamente tickets sintéticos en español generados a partir de un catálogo de 2.923 productos: 1.623 de Open Food Facts España (ODbL 1.0), 256 de Open Beauty Facts España (ODbL 1.0) y 1.044 entradas genéricas de comercio español escritas a mano. No se usaron tickets reales ni datos privados. El autor documenta además un estudio de escalado (Paper v3.0): ampliar `SN-TLoRA` de 150 a 847-848 pasos sube los trits modificados al 6,80 % pero estanca la puntuación en español `S_CITC` (71,12 → 71,49), empeora `ood_new19` (54,14 → 52,28) y en `CORD-200 v3.0` (`valid_line`, N=200) reduce ligeramente la J de Youden (73,58 → 72,49, p=0,303), aumenta los descartes falsos (11,91 % → 18,55 %, p=0,0001) y las reescrituras excesivas de nombres extranjeros (27,89 % → 41,14 %). Por eso la release canónica se mantiene en 150 pasos.

## Capacidades

- Clasificación de líneas de ticket en 15 categorías: fruta/verdura, carne/pescado/embutido, lácteos/huevos, pan/bollería, despensa/pasta/aceite, preparados/pizza/congelados, bebidas, snacks/dulces, higiene, limpieza/hogar, bazar/ropa, bar/restaurante, farmacia, gasolina/transporte/parking y descuento.
- Filtrado independiente de posición de líneas que no son artículos (pies de pago como TARJETA, TOTAL, IVA), devolviendo la categoría `-1` y el marcador `DESCARTAR`.
- Normalización básica del nombre del producto (mayúsculas a capitalización, limpieza de espaciado); el autor advierte que no debe usarse como normalizador libre de nombres.
- Salida estricta en JSON compacto de una sola línea con esquema `[[i,"Nombre limpio",c],...]`.
- Requiere modo determinista (`temperature=0.0`, `repeat_penalty=1.05`) y el prompt de sistema exacto con formato `0:TEXT` (sin espacio tras los dos puntos) para mantener la conformidad de esquema.
- Soporte de `llama-server` compatible con la API de endpoints de OpenAI (el repo está etiquetado como `endpoints_compatible`).
- No dispone de capacidades de visión, audio, tool calling general ni razonamiento multi-paso documentadas.

## Casos de uso

- Digitalización de tickets en aplicaciones de finanzas personales: el modelo recibe las líneas OCR de un ticket español y devuelve un array JSON con nombre normalizado y categoría para, por ejemplo, poblar un desglose de gasto por supermercado en una app móvil. Su tamaño (816 MB) permite ejecutarlo en el propio dispositivo, sin enviar datos de compra a un servidor.
- Contabilidad de gastos para pymes y asesorías: permite clasificar cientos de líneas de facturas simplificadas de comercio español en las 15 categorías y descartar los pies de pago (TARJETA, TOTAL, IVA) antes de volcar los datos a un ERP, con salida JSON directa.
- Control de gastos corporativos y dietas de empleados: al ejecutarse localmente con licencia MIT, un departamento de administración puede procesar tickets de viaje sin compartir información personal con terceros y con trazabilidad del modelo.
- Investigación sobre modelos ternarios en español: el repositorio incluye un parche de `llama.cpp` y benchmarks públicos `CORD-200 v3.0` reproducibles, lo que permite usar el modelo como referencia y base de experimentación en eficiencia de inferencia a 2 bits.
- Procesado OCR de facturas en el borde (edge AI): en un móvil Android de gama baja con 3 GB de RAM (caso citado: Redmi Note 5) puede atender en local el filtrado de líneas de un ticket sin necesidad de GPU dedicada.
- Pipelines de extracción documental combinados: conectando un OCR genérico con este modelo vía `llama-server` (API OpenAI compatible), el sistema encadena extracción de texto → clasificación JSON → almacenamiento estructurado; la salida determinista (`temperature=0.0`) facilita la validación automática del JSON.

## Benchmarks y rendimiento

El autor publica resultados sobre el conjunto público `CORD-200 v3.0` (`valid_line`, N=200) y sobre un conjunto en español `S_CITC`. La model card menciona los siguientes valores como ejercicio de escalado de pasos, no como comparativa de modelos:

| Metrica | 150 pasos (release canonica) | 847-848 pasos (seed 42) |
|---|---|---|
| S_CITC (es) | 71,12 | 71,49 |
| ood_new19 | 54,14 | 52,28 |
| CORD-200 v3.0 - J de Youden | 73,58 | 72,49 (p=0,303) |
| CORD-200 v3.0 - descartes falsos | 11,91 % | 18,55 % (p=0,0001) |
| Reescritura excesiva de nombres extranjeros | 27,89 % | 41,14 % |
| Trits modificados | 2,91 % | 6,80 % |

El autor también señala que la ganancia media de expansión de abreviaturas en entradas reales es de -2,16 (negativa) frente a `CER_in = 25,96 %`, lo que refuerza que el modelo no debe usarse como normalizador libre de nombres.

## Requisitos de hardware

- VRAM/RAM: 816,24 MB de pesos en `TQ2_0`; con overhead de contexto (`-c 2048` en el ejemplo) operable en 1-1,5 GB de memoria.
- Se ha verificado en un Redmi Note 5 con 3 GB de RAM (ARMv8.0-A) ejecutando el modelo en CPU; el autor incluye un microbenchmark GEMV para ARMv8.
- GPU recomendadas: no se especifican requisitos de GPU; el modelo es ternario y está pensado para CPU y dispositivos de borde. En GPU consumer (RTX 3060/4060 o superior) cabría con amplio margen por tamaño, pero no hay datos publicados de rendimiento.
- Despliegue: `llama.cpp` y `llama-server` (API compatible OpenAI) con el parche `llama_cpp_bitnet_2b4t.patch` aplicado; también conversión a GGUF con `conversion/bitnet.py` modificado.
- Latencia y throughput: no disponible en la información proporcionada.
- Pieza imprescindible de despliegue: las builds de `llama.cpp` sin `bitnet.hidden_activation` ejecutan `SiLU` en lugar de `ReLU^2` y producen salidas corruptas sin aviso; sin el parche, el modelo no es operativo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Centimo-BitNet-1.58b-2B-ES-Receipts v2.0 | 2,41 B (ternario `TQ2_0`) | no disponible | es | MIT | GGUF | Fine-tune de BitNet-b1.58-2B-4T para tickets españoles |
| microsoft/bitnet-b1.58-2B-4T | 2,41 B (ternario) | no disponible | multilingüe | MIT | safetensors/GGUF (según repo upstream) | Modelo base sin fine-tune para tickets |
| Modelos LLM generales de 1-3 B | no disponible | no disponible | no disponible | variable | GGUF | No se dispone de comparativa de rendimiento con datos publicados del autor |

No se han publicado resultados de benchmarks comparativos frente a otros modelos en la información disponible; el autor solo compara el checkpoint de 150 pasos con el de 847-848 pasos del mismo modelo.

## Limitaciones y advertencias

- Requiere el prompt de sistema exacto y el formato `0:TEXT` (sin espacio tras los dos puntos). Parafrasear el prompt o cambiar el espaciado degrada la conformidad del esquema.
- Debe ejecutarse con decodificación determinista (`temperature=0.0`, `repeat_penalty=1.05`). Los valores por defecto del GGUF heredados de upstream (`temperature=0.6`, `top_p=0.9`) producen salidas no deterministas si no se sobrescriben.
- Riesgo crítico de corrupción silenciosa: sin el parche `llama_cpp_bitnet_2b4t.patch`, `llama.cpp` ejecuta `SiLU` en lugar de `ReLU^2` y las salidas son incorrectas sin errores de compilación o de ejecución.
- No se recomienda como normalizador libre de nombres de producto: la ganancia de expansión de abreviaturas es negativa (-2,16) y provoca reescrituras excesivas de nombres extranjeros (hasta 27,89 % con la configuración canónica).
- Alcance limitado a tickets en español; no soporta otros idiomas de forma documentada.
- Los datos de entrenamiento son exclusivamente sintéticos generados a partir de catálogos de Open Food Facts y Open Beauty Facts (ODbL 1.0) y entradas escritas a mano; la distribución puede norepresentar toda la variabilidad de tickets reales de comercio español.
- Aumentar el número de pasos de entrenamiento (847-848) empeora los descartes falsos (11,91 % → 18,55 %) y las reescrituras de nombres extranjeros (27,89 % → 41,14 %), por lo que la release canónica de 150 pasos es la recomendada.
- La licencia MIT se mantiene igual que el modelo base; la atribución a Open Food Facts y Open Beauty Facts (ODbL 1.0) debe respetarse en el uso derivado.
- El metadato `general.description` del GGUF conserva la etiqueta `BitLoRA-STE` de la exportación v2.0 anterior, aunque el autor renombra el método a `SN-TLoRA` en el texto; no es un fallo funcional, pero puede confundir la lectura de la cabecera.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RHerAle/Centimo-BitNet-1.58b-2B-ES-Receipts-v2.0
- Modelo base: https://huggingface.co/microsoft/bitnet-b1.58-2B-4T-bf16
- Perfil del autor (LinkedIn): https://www.linkedin.com/in/ricardoherediaalessandrello
- PRs de `llama.cpp` relacionados con `bitnet.hidden_activation`: `ggml-org/llama.cpp` #25885, #26751, #33441 e issue #33597 (URLs sin información suficiente en la ficha; no disponibles literalmente)
