# wasi-master/indicxlit-onnx

## Resumen

IndicXlit ONNX int8 es una exportación del modelo IndicXlit v1.0 de AI4Bharat, realizada por el desarrollador wasi-master para su integración en el teclado WM Keyboard. Se trata de un sistema de transliteración neuronal bidireccional entre inglés y lenguas índicas, empaquetado en formato ONNX con cuantización dinámica int8 para reducir el tamaño y facilitar la inferencia en entornos de escritorio y móviles. El repositorio contiene dos pares encoder-decoder independientes: uno para inglés a lenguas índicas y otro para lenguas índicas a inglés.

El modelo original de AI4Bharat cubre 21 lenguas, aunque los metadatos del repositorio listan 13 lenguas índicas (asamés, bengalí, guyaratí, hindi, canarés, malabar, maratí, nepalí, oriya, panyabí, tamil, telugu y urdu) más el inglés. La relevancia actual radica en que ofrece transliteración ligera y ejecutable localmente sin dependencia de fairseq, lo que lo hace apto para teclados, correctores ortográficos y herramientas de accesibilidad en dispositivos con recursos limitados.

La arquitectura es un transformer encoder-decoder con decodificación de un solo paso y caché de autoatención propia. Los pesos están cuantizados dinámicamente a int8 en las matrices de multiplicación (MatMul), lo que reduce el tamaño total del paquete a unos 26 MB entre los cuatro ficheros ONNX. La licencia es MIT, lo que permite uso comercial sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (exportado de IndicXlit v1.0, sin fairseq) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 dinamica en pesos MatMul (ONNX) |
| Idiomas soportados | as, bn, gu, hi, kn, ml, mr, ne, or, pa, ta, te, ur, en (21 lenguas en el modelo original segun la model card) |
| Licencia | MIT (copyright 2022 AI4Bharat) |
| Formato de pesos | ONNX (.onnx, int8) + vocabulario .txt |

## Arquitectura y entrenamiento

El modelo original IndicXlit v1.0, desarrollado por AI4Bharat, es un transformer encoder-decoder entrenado para transliteración entre inglés y lenguas índicas. Esta exportación elimina la dependencia de fairseq e implementa un decodificador de un solo paso con su propia caché de autoatención, lo que permite invocaciones incrementales token a token sin reconstruir el estado completo en cada paso. Los pesos MatMul están cuantizados dinámicamente a int8, y los ficheros resultantes son de aproximadamente 6-7 MB cada uno (cuatro ficheros ONNX en total).

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. El modelo se distribuye a partir de los ficheros de release `indicxlit-en-indic-v1.0.zip` e `indicxlit-indic-en-v1.0.zip` de AI4Bharat, y se cita el trabajo *Aksharantar* (Madhani et al., 2022) como referencia académica. El script de exportación está publicado en el repositorio `wmkeyboard-data`.

## Capacidades

- Transliteración inglés a lenguas índicas (asamés, bengalí, guyaratí, hindi, canarés, malabar, maratí, nepalí, oriya, panyabí, tamil, telugu, urdu).
- Transliteración de lenguas índicas a inglés (modelo `indicxlit-latin-*`).
- Decodificación incremental con caché de autoatención propia.
- Inferencia local sin dependencias de fairseq ni de frameworks de deep learning pesados (solo runtime ONNX).
- Ejecución en entornos con recursos limitados gracias a la cuantización int8.
- No se documentan capacidades de generación de texto libre, razonamiento, código, matemáticas, visión, tool calling ni agentes; el modelo está especializado exclusivamente en transliteración.

## Casos de uso

- Teclados virtuales multilingües: el modelo permite escribir en alfabeto latino y obtener la transliteración en la escritura índica correspondiente, integrándose en el flujo de entrada de WM Keyboard con latencia baja gracias al tamaño reducido del paquete ONNX.
- Corrección y sugerencia ortográfica en lenguas índicas: dado un término escrito en caracteres latinos, el sistema puede proponer la forma nativa correcta, útil en correctores y autocompletado.
- Búsqueda multilingüe: normalizar consultas escritas en transliteración latina hacia la escritura nativa para mejorar la recuperación en motores de búsqueda sobre corpus índicos.
- Procesamiento de datos y etiquetado: convertir nombres propios, topónimos y entidades entre escrituras para tareas de anotación y limpieza de corpus.
- Aplicaciones de accesibilidad: facilitar la entrada de texto a usuarios que no dominan el teclado en escritura índica pero sí la transliteración latina.
- Herramientas de traducción y localización: preprocesar texto transliterado antes de pasarlo a un sistema de traducción automática o a un TTS.
- Sistemas empotrados y aplicaciones de escritorio: al ser ONNX int8 de ~26 MB, puede desplegarse en dispositivos sin GPU y con memoria limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamaño de los ficheros (6-7 MB por componente ONNX), la huella de memoria es muy reducida y cabe en CPU.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Cualquier GPU moderna (RTX 4090, A100, H100) aceleraría la inferencia pero no es necesaria.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo e incluso en CPU y dispositivos móviles.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), con integración directa en aplicaciones nativas; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje generativo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| IndicXlit ONNX int8 (este) | no disponible | no disponible | 13 índicas + en (21 en original) | MIT | ONNX int8 |
| IndicXlit v1.0 original (AI4Bharat) | no disponible | no disponible | 21 lenguas | MIT | fairseq |
| Otros transliteradores neuronales (p. ej. Google Transliteration) | no disponible | no disponible | variable | propietaria | API |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en transliteración; no es un modelo de lenguaje general y no debe usarse para generación de texto, razonamiento o código.
- La model card no documenta sesgos específicos; al entrenarse sobre corpus de AI4Bharat, puede heredar sesgos de representación de las lenguas y variantes cubiertas.
- Riesgo de alucinación limitado al ámbito de la transliteración: puede producir formas incorrectas en nombres propios, neologismos o palabras fuera del vocabulario de entrenamiento.
- La cobertura declarada en los metadatos es de 13 lenguas índicas más inglés, aunque el modelo original cubre 21; conviene verificar qué lenguas están realmente soportadas en esta exportación.
- No se documentan limitaciones de longitud de contexto; el decodificador de un solo paso con caché puede imponer restricciones prácticas no especificadas.
- Licencia MIT: permite uso comercial y modificación, pero exige mantener el aviso de copyright y citar a Madhani et al., *Aksharantar*, 2022.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño declarado del repo es 0.0 GB pese a contener ficheros de varios MB; conviene verificar la integridad de los ficheros mediante los SHA-256 publicados.

## Enlaces

- Hugging Face: https://huggingface.co/wasi-master/indicxlit-onnx
- Repositorio de datos y notas de construcción: https://github.com/wasi-master/wmkeyboard-data/blob/main/models/README.md
- Script de exportación: https://github.com/wasi-master/wmkeyboard-data/blob/main/scripts/export_indicxlit.py
- WM Keyboard: https://github.com/wasi-master/wmkeyboard
- IndicXlit (AI4Bharat): https://github.com/AI4Bharat/IndicXlit
