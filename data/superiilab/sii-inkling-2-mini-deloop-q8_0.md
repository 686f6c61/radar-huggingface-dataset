# superiilab/Sii-Inkling-2-Mini-Deloop-Q8_0

## Resumen

Sii-Inkling-2-Mini-Deloop-Q8_0 es un paquete de tipo "cápsula" (Sii Capsule) publicado por superiilab que no contiene pesos completos, sino un delta de 71.766 bytes con la información necesaria para reconstruir, a partir del GGUF base de ggml-org, la edición experimental "Deloop" de Inkling 2 Mini (27,82 GB en cuantización Q8_0) publicada por el usuario ilintar. Inkling 2 Mini es un modelo de la familia Inkling 2 de Thinking Machines Lab, del que esta ficha solo cubre la variante comunitaria Deloop en formato GGUF Q8_0 para ejecución local en CPU y Apple Silicon.

El problema que resuelve es logístico: distribuir una variante fina (fine-tune) de un modelo de más de 27 GB mediante un archivo de decenas de kilobytes que se aplica sobre el base verificando firmas y hashes SHA-256. La edición Deloop ajusta la salida final de atención y la normalización de salida para reducir texto repetido, manteniendo las tres pasadas del modelo original.

Es relevante para desarrolladores que quieran probar ediciones comunitarias de modelos locales con verificación criptográfica y mínimo ancho de banda, aunque se trata de un artefacto experimental, con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Inkling 2 Mini; detalles de atención no disponibles) |
| Parámetros totales | no disponible (el tamaño del archivo no permite inferir parámetros con fiabilidad) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0 (GGUF); el paquete en sí es un delta firmado |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (base de 27.820.099.264 bytes) + cápsula .siic de 71.766 bytes + recibo .siit de 1.238 bytes |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna de Inkling 2 Mini (tipo de atención, número de capas, dimensión de embeddings ni contexto máximo). Lo que sí se detalla es que la edición Deloop, realizada por ilintar sobre el modelo original de Thinking Machines Lab, modifica dos componentes: la salida final de la atención y la normalización de salida, con el objetivo de reducir la repetición de texto. Según la model card, las tres pasadas del modelo original permanecen intactas.

No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni sobre etapas de ajuste como RLHF o DPO. Tampoco se documenta el proceso de entrenamiento de la edición Deloop más allá del manifiesto de edición publicado por el autor (`edit-manifest.json`), que describe los dos cambios aplicados.

La innovación técnica principal del artefacto no es arquitectónica, sino de distribución: la cápsula Sii aplica un delta verificable sobre el base de ggml-org y comprueba que el archivo reconstruido coincide con el SHA-256 publicado por ilintar. La transferencia adicional es un 99,99974 % menor que descargar el modelo Deloop completo.

## Capacidades

- Generación de texto en inglés.
- Conversación de chat local mediante runtimes compatibles con Inkling 2 (por ejemplo, `llama-server` de llama.cpp).
- Ejecución en CPU de Apple Silicon (verificado en la model card con la build 12977 de `llama-server`).
- Reconstrucción y verificación criptográfica del modelo mediante Sii Unfold (firma del recibo y comprobación SHA-256 contra el emisor).
- No se documentan capacidades de visión: el proyector visual es un archivo separado y la cápsula restaura únicamente el GGUF de texto.
- No se documentan tool calling, function calling, modo agente ni modo de razonamiento extendido (aunque la descripción menciona que las tres pasadas del modelo original permanecen intactas).
- No se documenta soporte multilingüe más allá del inglés.

## Casos de uso

- Distribución de fine-tunes en equipos con ancho de banda limitado: en lugar de descargar 27,82 GB por cada nueva edición, se comparte un delta de 71,77 KB que se aplica sobre el base ya presente en la máquina.
- Reproducibilidad y auditoría de modelos: el recibo firmado y la comprobación SHA-256 permiten verificar que el GGUF restaurado es bit a bit idéntico al publicado por ilintar.
- Evaluación comparativa de ediciones: con el base ggml-org y el modelo Deloop en el mismo equipo, se pueden comparar las dos variantes con los mismos prompts para medir la reducción de repetición.
- Chat local en un Mac con Apple Silicon: el modelo restaurado se ejecuta con `llama-server` en CPU, útil para prototipos sin GPU dedicada.
- Investigación sobre ediciones de bajo coste: permite experimentar con ajustes de normalización de salida y de proyección de atención sin volver a publicar pesos completos.
- Archivado eficiente de modelos: almacenar el base una sola vez y conservar las variantes como cápsulas de decenas de kilobytes.
- Integración en flujos internos de CI: un script puede descargar la cápsula, verificar la firma y restaurar el modelo antes de ejecutar pruebas de regresión de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card solo reporta dos tiempos de restauración en un M1 Pro: 272,03 segundos con el base disponible y 677,11 segundos con el base y la salida en la misma unidad externa (sin contar descargas). También indica que tres comprobaciones cortas de texto, incluida una de seguimiento, coincidieron con el modelo Deloop independiente en CPU de Apple Silicon; no se detalla la metodología ni el alcance de esas pruebas.

## Requisitos de hardware

- Almacenamiento: unos 55,64 GB en total para mantener el base y la salida restaurada, más espacio temporal. Se recomienda SSD.
- VRAM/RAM para inferencia: no disponible. El archivo Q8_0 ocupa 27.820.099.264 bytes (~27,82 GB), por lo que la carga completa requiere al menos esa cantidad de memoria más el overhead del runtime; en la práctica, ejecución en CPU con memoria unificada o RAM del sistema.
- GPU recomendadas: no disponible. La model card solo menciona ejecución verificada en CPU de Apple Silicon (M1 Pro).
- ¿Cabe en GPU de consumo? No disponible; 27,82 GB en Q8_0 supera la VRAM de GPUs de consumo típicas (24 GB), salvo configuraciones con offload parcial o memoria compartida.
- Opciones de despliegue: `llama.cpp` (`llama-server`, build 12977 en las pruebas del autor), Sii Unfold para restaurar la cápsula. No se documentan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles; solo se publican tiempos de restauración, no de inferencia.

## Comparativa con modelos similares

| Modelo | Formato | Cuantización | Tamaño | Licencia | Notas |
|---|---|---|---|---|---|
| Sii-Inkling-2-Mini-Deloop-Q8_0 (esta ficha) | GGUF + delta .siic | Q8_0 | Base 27,82 GB + cápsula 71,77 KB | Apache 2.0 | Edición Deloop restaurada sobre base ggml-org; experimental |
| ggml-org/Inkling-2-Mini-GGUF | GGUF | Q8_0 | 27,82 GB (aprox.) | no disponible en la información | Base oficial de referencia para la cápsula |
| ilintar/Inkling_2_Mini_deloop-GGUF | GGUF | Q8_0 | 27,82 GB | no disponible en la información | Edición Deloop completa, descarga directa |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | no disponible | no disponible en la información | Modelo original de Thinking Machines Lab |

## Limitaciones y advertencias

- El paquete no es autónomo: requiere el GGUF base de ggml-org (27,82 GB) y espacio adicional para la salida restaurada.
- Solo restaura el modelo de texto; el proyector visual y cualquier otro componente deben obtenerse por separado.
- Herramienta de restauración propietaria: Sii Unfold requiere registro en superii.site y un instalador distribuido mediante script de shell (`install-unfold.sh`).
- Las pruebas de paridad del autor son tres comprobaciones cortas de texto; no hay evaluación sistemática de calidad frente al modelo original ni frente al base.
- Edición experimental de la comunidad: los ajustes en la salida de atención y en la normalización final pueden alterar el comportamiento fuera de los prompts probados.
- Descargas y likes nulos en la fecha de consulta: no hay evidencia de adopción ni de soporte activo.
- Licencia Apache 2.0 en la cápsula, pero la licencia de los modelos base y del modelo original no se detalla en la información disponible; conviene verificarla antes de un uso comercial.
- Idiomas: solo inglés declarado.
- No se documentan sesgos, tasa de alucinación, contexto máximo ni rendimiento en tareas agénticas o de código.
- En producción, la verificación de firma y hash es imprescindible: el delta modifica pesos y un archivo manipulado podría pasar desapercibido sin la comprobación SHA-256.

## Enlaces

- Página en Hugging Face: https://huggingface.co/superiilab/Sii-Inkling-2-Mini-Deloop-Q8_0
- Descarga directa de la cápsula: https://huggingface.co/superiilab/Sii-Inkling-2-Mini-Deloop-Q8_0/resolve/main/Inkling-2-Mini-Deloop-Q8_0.siic?download=true
- Recibo firmado: https://huggingface.co/superiilab/Sii-Inkling-2-Mini-Deloop-Q8_0/blob/main/Inkling-2-Mini-Deloop-Q8_0.siit
- Modelo base ggml-org: https://huggingface.co/ggml-org/Inkling-2-Mini-GGUF
- Archivo base Q8_0 (fijado): https://huggingface.co/ggml-org/Inkling-2-Mini-GGUF/blob/0bdc580634ceac4c4d921f452777bf44228de9af/Inkling-2-Mini-Q8_0.gguf
- Edición Deloop completa de ilintar: https://huggingface.co/ilintar/Inkling_2_Mini_deloop-GGUF
- Manifiesto de edición de Deloop: https://huggingface.co/ilintar/Inkling_2_Mini_deloop-GGUF/blob/119a628df78f0fa72d970e01e30bdadbc1d0bdf2/edit-manifest.json
- Modelo original de Thinking Machines Lab: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Página de la release en superii.site: https://superii.site/models/releases/sii/Inkling-2-Mini-Deloop-Q8_0
- Registro de release (tiempos de restauración): https://superii.site/capsules/Inkling-2-Mini/catalog.json
- Instalador de Sii Unfold: https://superii.site/install-unfold.sh
- Registro en Super ii: https://superii.site/sign-up?redirect_url=%2Faccount
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
