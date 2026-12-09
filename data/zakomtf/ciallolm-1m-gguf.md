# ZakoMTF/CialloLM-1M-GGUF

## Resumen

CialloLM-1M-GGUF es un modelo de lenguaje de un millón de parámetros publicado por ZakoMTF en formato GGUF, pensado exclusivamente para producir una respuesta fija. No es un modelo conversacional ni un asistente: su comportamiento esperado es devolver siempre la cadena `Ciallo～(∠・ω< )⌒★` independientemente de la entrada. El repositorio incluye además un archivo GBNF (grammar) que, cargado explícitamente en un motor compatible con llama.cpp, restringe la generación a esa única salida.

Su relevancia es más didáctica que práctica: sirve como ejemplo mínimo de despliegue GGUF con restricción gramatical, útil para probar pipelines de inferencia, validar el soporte de `--grammar-file` en llama.cpp o demostrar cómo separar pesos y gramática en dos artefactos independientes. El tamaño del repositorio es de 0,0 GB y no se han publicado resultados de benchmarks, datos de entrenamiento ni detalles de arquitectura más allá del recuento de parámetros.

La licencia MIT permite uso, modificación y redistribución conservando el aviso de copyright. El modelo solo declara soporte de inglés, aunque su salida fija no depende del idioma de entrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de 1M de parámetros; sin detalle de capas ni tipo de transformer) |
| Parametros totales | 1.000.000 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuye en GGUF; no se especifica el nivel de cuantización) |
| Idiomas soportados | en (declarado) |
| Licencia | MIT |
| Formato de pesos | GGUF (con archivo GBNF adjunto para restricción gramatical) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna, el número de capas, la dimensión de los embeddings ni el mecanismo de atención. El dato objetivo disponible es el recuento de parámetros: 1.000.000. No se documenta si es un transformer denso, una versión destilada o un modelo entrenado desde cero para una tarea de copia fija.

Tampoco hay información sobre el corpus de entrenamiento, el número de tokens procesados, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. La model card únicamente describe el comportamiento esperado y el uso del archivo GBNF, sin detallar el proceso de entrenamiento. La innovación técnica destacable no está en el modelo en sí, sino en el empaquetado: la separación explícita entre pesos GGUF y gramática GBNF, que obliga a cargar el archivo de gramática en tiempo de inferencia para obtener la salida estricta.

## Capacidades

- Generación de una única cadena fija: `Ciallo～(∠・ω< )⌒★`, con independencia de la entrada.
- Restricción gramatical mediante GBNF cuando el motor de inferencia carga `model.gbnf` explícitamente.
- Compatibilidad con llama.cpp y motores que acepten GGUF y el parámetro `--grammar-file`.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene capacidades multilingües reales: el campo de idioma declara solo inglés y la salida es un literal fijo.
- No dispone de modo de razonamiento, visión, audio ni otras modalidades.
- No es apto para respuesta a preguntas, resumen, traducción ni generación de código.

## Casos de uso

- Prueba de humo de llama.cpp: verificar que una instalación concreta reconoce `--grammar-file` y aplica correctamente una gramática GBNF, usando el modelo como caso mínimo reproducible.
- Validación de pipelines de CI/CD para GGUF: comprobar que el proceso de descarga, carga y generación con gramática produce exactamente la cadena esperada y falla si el motor ignora la gramática.
- Demostración docente de generación restringida: ilustrar en un taller la diferencia entre muestrear desde los pesos y forzar una salida mediante gramática, con un coste computacional despreciable.
- Test de integración de servidores compatibles con endpoints: comprobar el flujo de petición/respuesta de una API que envuelva llama.cpp, sin depender de la calidad del modelo.
- Referencia de empaquetado de repositorios GGUF: ejemplo de estructura `model.gguf` + `model.gbnf` + `README.md` para documentar artefactos separados.
- Benchmark de latencia mínima: medir el coste fijo de arranque y de generación de 32 tokens con `--n-predict 32 --temp 0` en distintos hardwares, aislando el overhead del motor del coste del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en cualquier cuantización razonable, dado el tamaño de 1M de parámetros y un repositorio de 0,0 GB.
- GPU recomendadas: cualquier GPU con soporte CUDA, Metal o Vulkan es suficiente; también es viable la inferencia en CPU.
- Cabe en cualquier GPU de consumo, incluidas integradas y modelos antiguos; no requiere GPU dedicada.
- Opciones de despliegue: llama.cpp (CLI con `--grammar-file`), y servidores que expongan llama.cpp con soporte de gramática. Ollama y otros wrappers no cargan `model.gbnf` automáticamente, por lo que hay que verificar que acepten parámetros de gramática.
- Latencia y throughput: no disponibles de forma publicada; por el tamaño, se espera un coste de generación dominado por el overhead del motor más que por el cómputo del modelo.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de propósito equivalente (salida fija con restricción GBNF) ni se dispone de datos de rendimiento para contrastar con alternativas de tamaño similar.

## Limitaciones y advertencias

- No es un modelo de propósito general: no responde preguntas, no ejecuta instrucciones y no genera código.
- Sin GBNF cargado explícitamente, la salida puede variar según los pesos, el prompt y los parámetros de generación; el archivo de gramática no se aplica por el mero hecho de estar en el repositorio.
- La coincidencia exacta de la cadena depende de caracteres especiales (tilde de ancho completo `～`, espacios, paréntesis y símbolos), por lo que cualquier discrepancia en la gramática rompe el comportamiento esperado.
- Riesgo de alucinación no aplicable en el sentido habitual, pero sí de desviación de la salida fija si no se fuerza la gramática.
- Soporte de idioma declarado únicamente en inglés; sin capacidades multilingües verificadas.
- No hay información publicada sobre sesgos, datos de entrenamiento ni evaluación de seguridad.
- Licencia MIT: permite uso comercial, modificación y redistribución conservando el aviso de copyright y la licencia; no impone restricciones adicionales.
- En producción, no debe desplegarse como asistente ni como componente de un sistema que espere respuestas útiles; su único uso defendible es como fixture de pruebas o demostración.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZakoMTF/CialloLM-1M-GGUF
- Documentación de la CLI de llama.cpp (referenciada en la model card): https://github.com/ggml-org/llama.cpp/blob/master/tools/cli/README.md
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
