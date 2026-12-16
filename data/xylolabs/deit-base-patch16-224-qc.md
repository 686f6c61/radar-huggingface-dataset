# Xylolabs/deit-base-patch16-224-QC

## Resumen

`Xylolabs/deit-base-patch16-224-QC` es una compilación cuantizada del modelo de clasificación de imágenes `facebook/deit-base-patch16-224` (Data-efficient Image Transformer, ViT-Base con parches de 16x16 y entrada de 224x224 píxeles) orientada a la NPU Hexagon de Qualcomm. El autor, Xylolabs, distribuye los binarios de contexto QNN (Qualcomm Neural Network) en un build estático `W8A16`, es decir, pesos cuantizados a 8 bits y activaciones en 16 bits, ejecutables mediante `onnxruntime-qnn`.

El modelo resuelve clasificación de imágenes sobre ImageNet-1K con una entrada fija de `1x3x224x224`, y su interés radica en que permite ejecutar un transformer de visión en hardware de borde con NPU Hexagon (HTP v68) sin necesidad de recompilar el grafo. El repositorio ocupa 0,1 GB y el binario principal declarado en la model card pesa 129,24 MB.

La relevancia es acotada pero concreta: es un artefacto de despliegue para placas con SoC Qualcomm (por ejemplo, QCS6490 DragonWing), no un modelo entrenado desde cero ni una variante con mejoras de precisión respecto al original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (DeiT-Base, patch 16x16, 224x224), compilado como grafo QNN para Hexagon NPU |
| Parametros totales | No disponible en la informacion proporcionada (el modelo base DeiT-Base tiene ~86 M, dato no confirmado en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (clasificacion de imagen, entrada fija 1x3x224x224) |
| Tipos de cuantizacion | W8A16 estatico (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | No disponible (tarea de vision, sin componente de texto) |
| Licencia | Apache-2.0 (heredada de facebook/deit-base-patch16-224) |
| Formato de pesos | Binarios de contexto QNN en ONNX (`*_w8a16_htpv68_ctx.onnx`), mas fichero de evaluacion `*_eval.npz` y script `run_edge_vision_qc.py` |

## Arquitectura y entrenamiento

El artefacto es una compilacion, no un entrenamiento nuevo. La arquitectura subyacente es DeiT-Base, un Vision Transformer con parches de 16x16 sobre imagenes de 224x224, entrenado originalmente por Meta (facebook) sobre ImageNet-1K con destilacion de un modelo profesor (RegNet) para reducir los requisitos de datos frente a ViT. La model card no aporta detalles sobre el dataset de destilacion, el numero de tokens ni si hubo fases de ajuste adicionales.

La innovacion tecnica de esta publicacion esta en el pipeline de despliegue: el grafo se compila a un contexto QNN estatico para Hexagon HTP v68 en modo `burst`, con cuantizacion W8A16. La model card reporta una similitud coseno de 0,994555 frente a FP32 sobre la salida, lo que indica una degradacion numerica pequena pero medible. No se mencionan tecnicas como decodificacion especulativa, atencion lineal ni otras modificaciones arquitectonicas; el modelo conserva la atencion completa estandar de DeiT.

## Capacidades

- Clasificacion de imagenes de una sola etiqueta sobre las 1000 clases de ImageNet-1K.
- Entrada fija `1x3x224x224`; no admite resoluciones dinamicas ni lotes variables en el binario compilado.
- Ejecucion en NPU Hexagon mediante `onnxruntime-qnn`, con el backend QNN.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo de razonamiento, vision generativa, audio ni deteccion de objetos; unicamente clasificacion.

## Casos de uso

- Clasificacion en el borde en placas QCS6490 DragonWing: el binario W8A16 se ejecuta a 16,88 FPS con latencia mediana de 59,253 ms, adecuado para inspeccion visual en tiempo casi real en dispositivos con NPU Hexagon.
- Control de calidad en linea de produccion: clasificar piezas o productos en cadenas de montaje donde la inferencia debe ocurrir localmente, sin enviar imagenes a la nube, aprovechando el consumo reducido de la NPU.
- Filtrado previo en camaras inteligentes: descartar o etiquetar fotogramas por clase antes de activar etapas mas costosas (deteccion, segmentacion o subida a servidor).
- Clasificacion de residuos o materiales en dispositivos de reciclaje: el modelo asigna una de las 1000 clases de ImageNet y un mapeo posterior agrupa las clases en categorias de residuo.
- Prototipado de pipelines de vision cuantizada: sirve como referencia para validar el flujo `hf download` + `onnxruntime-qnn` + script de evaluacion antes de compilar modelos propios con el mismo toolchain.
- Verificacion de precision tras cuantizacion: el fichero `deit-base-patch16-224_eval.npz` y la metrica de coseno frente a FP32 permiten auditar la perdida de exactitud en un despliegue concreto.
- Clasificacion offline en entornos sin conectividad: al ser un binario local de 129,24 MB, puede embeberse en dispositivos con almacenamiento limitado y operar sin red.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, entrada `1x3x224x224`):

| Hardware | Precision | Binario | Throughput | Latencia mediana | Coseno vs FP32 |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W8A16 | 129,24 MB | 16,88 FPS | 59,253 ms | 0,994555 |

No se han publicado resultados de benchmarks de precision (top-1/top-5 en ImageNet-1K) en la informacion disponible. La model card remite a `BENCHMARKS.md` para el desglose completo, pero su contenido no esta incluido en la informacion proporcionada.

## Requisitos de hardware

- VRAM: no aplica en el sentido de GPU; el binario esta pensado para la NPU Hexagon integrada en SoC Qualcomm. El peso del binario es de 129,24 MB.
- GPU recomendadas: no disponible; el artefacto no esta orientado a GPU NVIDIA/AMD, sino a Hexagon HTP v68 (verificado en QCS6490 DragonWing).
- Compatibilidad con GPU de consumo: no. El grafo QNN compilado no es portable a RTX 4090, A100 ni H100 sin recompilacion.
- Opciones de despliegue: `onnxruntime` + `onnxruntime-qnn` sobre dispositivos con NPU Hexagon. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son runtimes de texto y no aplican).
- Latencia y throughput estimados: 59,253 ms de latencia mediana y 16,88 FPS en QCS6490 DragonWing con HTP v68 en modo `burst`. No hay datos para otros SoC.
- Dependencias del script de ejemplo: `onnxruntime`, `onnxruntime-qnn`, `numpy` y `huggingface-hub`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/deit-base-patch16-224-QC | No disponible en la ficha (base DeiT-Base) | Imagen fija 1x3x224x224 | 16,88 FPS y 59,253 ms en QCS6490; coseno 0,994555 vs FP32 | Apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| facebook/deit-base-patch16-224 | No disponible en la informacion | Imagen 224x224 | No disponible en la informacion | Apache-2.0 | Hugging Face (modelo original en FP32) |
| Otras compilaciones QNN de clasificadores ViT | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa relevante es frente al modelo original `facebook/deit-base-patch16-224`: la version QC anade el formato QNN para Hexagon y la cuantizacion W8A16 a costa de una perdida de fidelidad numerica (coseno 0,994555). No se dispone de datos de terceros comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos: hereda los sesgos de ImageNet-1K y del modelo original; la model card no documenta analisis de sesgo.
- Alucinacion: no aplica en el sentido generativo, pero si existe riesgo de clasificacion erronea con confianza alta, especialmente tras cuantizar a W8A16.
- Contexto e idioma: entrada de imagen fija `1x3x224x224`; no hay soporte de texto ni de resoluciones dinamicas en el binario compilado.
- Licencia: Apache-2.0 heredada de `facebook/deit-base-patch16-224`; el uso comercial esta permitido con las obligaciones habituales de la licencia (incluir aviso y NOTICE).
- Portabilidad: el binario esta compilado para Hexagon HTP v68 en modo `burst`; no funcionara en otras versiones de HTP ni en GPU sin recompilacion.
- Marcas: proyecto comunitario independiente, sin afiliacion ni respaldo de Qualcomm Incorporated; Qualcomm, Dragonwing y Hexagon son marcas de Qualcomm.
- Madurez: el repositorio registra 0 descargas y 0 likes, y fue creado y actualizado el mismo dia (16 de diciembre de 2026), por lo que no hay evidencia de uso en produccion.
- Rendimiento: solo hay mediciones en un unico SoC (QCS6490); no se han publicado cifras de precision top-1/top-5 en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/deit-base-patch16-224-QC
- Modelo base: https://huggingface.co/facebook/deit-base-patch16-224
- Repositorio de assets del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Fichero de benchmarks referenciado: BENCHMARKS.md (en el propio repositorio de Hugging Face)
- Fichero de licencia y avisos: NOTICE (en el propio repositorio de Hugging Face)
