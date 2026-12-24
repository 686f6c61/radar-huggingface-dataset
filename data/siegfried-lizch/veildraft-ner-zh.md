# siegfried-lizch/veildraft-ner-zh

## Resumen
VeilDraft NER ZH es una familia de dos modelos de reconocimiento de entidades nombradas (NER) en chino, desarrollada por el usuario siegfried-lizch, destinada a documentos de oficina sensibles en los ambitos gubernamental, financiero, legal y contable. El objetivo es detectar localmente, antes de compartir un documento o enviarlo a un sistema de IA, entidades como organizaciones, alias, nombres de personas, direcciones y denominaciones de valores. La inferencia es completamente offline sobre CPU mediante ONNX Runtime en INT8.

El proyecto ofrece dos variantes: una base (12 capas, circa 110 millones de parametros) y una large (24 capas, circa 330 millones de parametros), ambas derivadas de los modelos HFL Chinese RoBERTa (`hfl/chinese-roberta-wwm-ext` y `hfl/chinese-roberta-wwm-ext-large`). Sobre el encoder se anade una cabeza de clasificacion de secuencias con 13 etiquetas BIO, entrenada con 11.993 fragmentos publicos y 3.504 ejemplos sinteticos. El modelo base pesa 153 MB en INT8 y el large 394 MB.

Es relevante ahora porque propone un enfoque de privacidad por diseno: el modelo y las reglas asociadas corren en un portatil de oficina con 8 GB de RAM, sin conexion a red. La model card advierte que las metricas publicadas corresponden al flujo completo de VeilDraft (reglas integradas mas modelo), no a la inferencia directa del ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (HFL Chinese RoBERTa WWM) con cabeza de clasificacion de secuencias de 13 etiquetas BIO |
| Parametros totales | circa 110 M (variante base); circa 330 M (variante large) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; la model card recomienda ventanas de hasta 124 caracteres con paso de 100 |
| Tipos de cuantizacion | INT8 (ONNX cuantizado) |
| Idiomas soportados | chino (`zh`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`int8.onnx`), `tokenizer.json`, `manifest.json` |

## Arquitectura y entrenamiento
Ambos modelos parten de los checkpoints chinos de HFL para RoBERTa con Whole Word Masking (`hfl/chinese-roberta-wwm-ext` y `hfl/chinese-roberta-wwm-ext-large`). Sobre el encoder se monta una cabeza token classification con 13 clases: `O` mas las etiquetas `B`/`I` para `org`, `person`, `public`, `alias`, `address` y `security_name`. Tras el ajuste fino se exporta a ONNX y se cuantiza a INT8, con lo que se elimina la necesidad de GPU.

El conjunto de entrenamiento se compone de 11.993 fragmentos de material publico y 3.504 ejemplos sinteticos, con un conjunto de desarrollo de 1.300 fragmentos y un conjunto de evaluacion independiente de 499. La model card no indica numero de tokens totales ni si hubo RLHF o DPO, y aclara que no se distribuyen los textos originales de entrenamiento. Los detalles de procedencia y particiones se recogen en `DATA_PROVENANCE.md` dentro del repositorio.

## Capacidades
- Reconocimiento de entidades en texto chino: organizaciones (`org`), personas (`person`), entidades publicas (`public`), alias (`alias`), direcciones (`address`) y denominaciones de valores (`security_name`).
- Clasificacion a nivel de token y decodificacion BIO mediante rutas legales, offsets y umbrales definidos en `manifest.json`.
- Ejecucion totalmente offline en CPU con ONNX Runtime 1.23.2, sin llamadas de red ni subida de datos.
- Flujo por ventanas con solapamiento (hasta 124 caracteres por ventana, paso 100) y deduplicacion entre ventanas.
- Integracion con el escritorio VeilDraft como modo de reconocimiento "equilibrado" (modelo base) o "fino" (modelo large).
- No dispone de soporte de tool calling, agentes, vision ni audio. No es un modelo generativo.

## Casos de uso
- Redaccion de documentos gubernamentales: antes de compartir un expediente entre administraciones, el modelo marca nombres de personas, organismos y direcciones sobre el texto; su ambito declarado incluye pliegos y comunicaciones oficiales, donde la model card reporta una cobertura cooperativa del 71-72 % de organizaciones y alias.
- Revision de contratos y escritos juridicos: en un texto de 10.000 caracteres el flujo completo tarda aproximadamente 6 segundos (base) o 13 segundos (large) en CPU de cuatro hilos, lo que lo hace adecuado para una revision interactiva previa a un procedimiento de conflicto de intereses o al tramite telematico.
- Analisis de cuentas e informes contables: en el bloque contable y financiero la model card reporta cobertura cooperativa del 94 % con un 100 % de precision en las sugerencias, lo que sirve como primera pasada de anonimizacion antes de enviar un Estado Financiero a un revisor externo.
- Operaciones de banca de inversion y emisiones de deuda: deteccion de denominaciones de valores y organismos emisores en memorandos, con cobertura cooperativa del 71 % (base) y 78 % (large) en el bloque de bonos y corporaciones publicas.
- Cumplimiento y proteccion de datos: integrado en el escritorio VeilDraft, permite detectar antes de exportar los campos que podrian constituir informacion personal (nombres, direcciones) y sustituirlos por marcadores, evitando salidas fuera de la red corporativa.
- Integracion en herramientas propias: el repositorio expone un ejemplo en Python con `onnxruntime` y `tokenizers` para llamar directamente al ONNX; encaja en un microservicio interno de revision documental siempre que se implementen ventanas, offsets y umbrales propios.
- Revision de expedientes de gestion administrativa (licitaciones y expedientes): el modelo actua como segunda pasada despues de reglas heuristicas, recuperando nombres que las reglas no capturan (la model card reporta recuperacion del 92-90 % en ese bloque, con precision del 97-100 %).

## Benchmarks y rendimiento
La model card publica resultados de evaluacion del flujo completo "reglas integradas + modelo" sobre 499 fragmentos publicos independientes de cinco sectores. No son reproducibles mediante inferencia ONNX directa. La tabla siguiente resume las cifras declaradas:

| Escenario | Metrica | Base | Large |
|---|---|---|---|
| Bonos y corporaciones publicas | Cobertura cooperativa de organizaciones y alias | 71 % | 78 % |
| Bonos y corporaciones publicas | Recuperacion de nombres fuera de reglas (precision) | 97 % (96 %) | 97 % (100 %) |
| IPO y capital | Cobertura cooperativa de organizaciones y alias | 51 % (97 %) | 58 % (97 %) |
| IPO y capital | Recuperacion de nombres fuera de reglas | 86 % | 76 % |
| Documentos oficiales y licitaciones | Cobertura cooperativa | 71 % | 72 % |
| Documentos oficiales y licitaciones | Recuperacion de nombres fuera de reglas (precision) | 92 % (97 %) | 90 % (100 %) |
| Legal y sanciones administrativas | Cobertura cooperativa (precision) | 83 % (100 %) | 83 % (100 %) |
| Legal y sanciones administrativas | Recuperacion de nombres fuera de reglas (precision) | 94 % (100 %) | 94 % (100 %) |
| Contabilidad, finanzas y valoracion de activos | Cobertura cooperativa (precision) | 94 % (100 %) | 94 % (100 %) |

La model card no publica resultados en benchmarks generales como MMLU, HumanEval o GSM8K, al tratarse de un modelo de token classification. Tampoco hay datos de F1 o precision global del propio clasificador ONNX sin las reglas.

## Requisitos de hardware
- Inferencia en CPU: `CPUExecutionProvider` de ONNX Runtime 1.23.2, sin necesidad de GPU.
- Memoria adicional declarada: aproximadamente 0,4 GB para la variante base y 0,9 GB para la large, sobre unos 0,2 GB del escritorio VeilDraft.
- Configuracion minima: 4-8 GB de RAM; 8 GB recomendado para la base con varias ventanas abiertas y 12-16 GB o mas para la variante large.
- GPU recomendadas: no disponibles; el proyecto no contempla despliegue en GPU.
- Opciones de despliegue: ONNX Runtime (API de Python o C++), integracion nativa en el escritorio VeilDraft mediante la variable de entorno `VEILDRAFT_NER_DIR`; vLLM, llama.cpp, Ollama y TGI no aplican a este formato.
- Latencia declarada (CPU de cuatro hilos, Windows): carga inicial de 0,4 s (base) y 0,9 s (large); escaneo de 10.000 caracteres en unos 6 s (base) y 13 s (large); 50.000 caracteres en unos 32 s (base) y 1 minuto (large). El modo basado solo en reglas procesa 10.000 caracteres en menos de 0,5 s.
- Tamano en disco: 153 MB (base INT8) y 394 MB (large INT8); el repositorio completo ocupa 0,5 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue | Observaciones |
|---|---|---|---|---|---|
| VeilDraft NER ZH base | circa 110 M | Ventana recomendada de 124 caracteres | Apache-2.0 | ONNX INT8 CPU | OFFLINE; 13 etiquetas BIO; afinado a dominios gubernamental, financiero y legal |
| VeilDraft NER ZH large | circa 330 M | Ventana recomendada de 124 caracteres | Apache-2.0 | ONNX INT8 CPU | Misma taxonomia, mayor coste por documento |
| `hfl/chinese-roberta-wwm-ext` | circa 102 M | 512 tokens | MIT (repositorio HFL) | PyTorch / Transformers | Modelo base sin cabeza NER; requiere ajuste |
| `hfl/chinese-roberta-wwm-ext-large` | circa 325 M | 512 tokens | MIT (repositorio HFL) | PyTorch / Transformers | Modelo base sin cabeza NER; requiere ajuste |

No hay comparativa cuantitativa publicada frente a otros modelos NER chinos (como los de la familia `uer` o `bert-base-chinese` afinados), por lo que el rendimiento relativo es no disponible.

## Limitaciones y advertencias
- Ambito reducido: el modelo esta pensado para texto chino de oficina; la model card indica que no se ha validado con imagenes escaneadas, dialectos, otros idiomas ni todos los acronimos sectoriales.
- Las metricas publicadas corresponden al flujo "reglas + modelo + reconsolidacion bidireccional". Tomar el argmax del ONNX directamente no reproduce esas cifras.
- Riesgo de falsos positivos y negativos; existen ambiguedades de nombres homonimos y errores de frontera en entidades. La propia model card pide revision humana de las predicciones de baja confianza.
- No debe usarse para determinar la identidad de una persona ni para decisiones que afecten a sus derechos; no detecta marcas de agua, firmas, metadatos ni partes ocultas del documento.
- El repositorio pesa 0,5 GB y los tests rapidos muestran 0 descargas y 1 like en el momento de la consulta; no hay evidencia publica de adopcion.
- El repositorio indica que no se distribuyen los textos originales de entrenamiento, por lo que no es verificable la composicion exacta del conjunto de datos.
- La cobertura en el escenario de IPO y capital es baja (51-58 % de organizaciones y alias), por lo que conviene complementarla con revisión manual.
- La licencia Apache-2.0 permite uso comercial, pero cualquier redistribucion debe conservar la cabecera de licencia y el aviso de cambios; no se han indicado restricciones adicionales por parte del autor.

## Enlaces
- Hugging Face: https://huggingface.co/siegfried-lizch/veildraft-ner-zh
- Documento de procedencia (referenciado en la model card, ruta relativa): DATA_PROVENANCE.md
- Repositorio del proyecto VeilDraft: https://github.com/siegfried-lizch/veildraft
- Modelo base (HFL Chinese RoBERTa WWM): https://huggingface.co/hfl/chinese-roberta-wwm-ext
- Modelo base large (HFL Chinese RoBERTa WWM large): https://huggingface.co/hfl/chinese-roberta-wwm-ext-large
