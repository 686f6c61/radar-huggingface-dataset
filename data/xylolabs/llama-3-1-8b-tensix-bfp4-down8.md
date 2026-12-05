# Xylolabs/Llama-3.1-8B-Tensix-BFP4-Down8

## Resumen

Llama-3.1-8B-Tensix-BFP4-Down8 es una cuantizacion del modelo meta-llama/Llama-3.1-8B realizada por Xylolabs, empaquetada especificamente para las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). No se trata de un modelo nuevo, sino de una conversion de pesos del transformer denso de 8.030 millones de parametros de Meta a formatos de coma flotante por bloques (block floating point) que el hardware Tensix puede ejecutar de forma nativa mediante la pila tt-metal/ttnn.

La variante concreta de este repositorio aplica bfloat4_b a las proyecciones de atencion y a las puertas gate/up del MLP, bfloat8_b a la proyeccion down del MLP y mantiene el resto en bf16. El resultado ocupa 6,967 GB empaquetados frente a los 16,06 GB del modelo en bf16, con una divergencia media de KL de 0,03860 respecto a bf16 medida sobre 8.184 posiciones de texto en ingles y coreano.

Su relevancia es practica para quienes despliegan inferencia en aceleradores Tenstorrent: permite ejecutar un Llama 3.1 de 8B en NPU con un consumo de memoria sustancialmente menor y una degradacion de calidad acotada (el limite declarado es 1,5 veces el KL de la referencia Q4_K_M de llama.cpp). Es un modelo preentrenado, sin plantilla de chat, orientado a continuacion de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.1), pesos cuantizados a block floating point |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Llama 3.1, 128.000 tokens) |
| Tipos de cuantizacion | bfloat4_b (atencion y MLP gate/up), bfloat8_b (MLP down), bf16 (resto); existe tambien una carpeta bfp8 completa |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th (segun metadatos de la model card) |
| Licencia | Llama 3.1 Community License (con Acceptable Use Policy) |
| Formato de pesos | safetensors (empaquetado Tensix), con scripts pack_tensix.py y verify_grid.py |

## Arquitectura y entrenamiento

El modelo subyacente es Llama 3.1 8B de Meta: un transformer decoder-only denso con atencion por grupos (GQA), normalizacion RMSNorm y activacion SwiGLU, entrenado por Meta sobre billones de tokens. Xylolabs no reentrena el modelo; aplica un proceso de cuantizacion post-entrenamiento (GPTQ, segun el nombre del repositorio de codigo tensix-bfp-gptq) que produce pesos en formatos block floating point compatibles con el hardware Tensix.

La innovacion tecnica reside en el empaquetado para tt-metal/ttnn: cada matriz se convierte a tensores TILE_LAYOUT en DRAM del dispositivo, con un mapeo declarado en quant4.json que indica el formato aplicado a cada capa. El repositorio incluye utilidades para empaquetar en la NPU y verificar el round-trip de los valores empaquetados. La asignacion asimetrica de precision (4 bits en atencion y gate/up, 8 bits en down) busca concentrar el error donde menos afecta a la salida, manteniendo el KL medio dentro del limite declarado de 1,5 veces el de Q4_K_M.

## Capacidades

- Generacion de texto y continuacion de texto (modelo preentrenado, sin plantilla de chat).
- Razonamiento y conocimiento general heredados del modelo base Llama 3.1 8B.
- Generacion de codigo y matematicas basicas, segun las capacidades del modelo original.
- Soporte multilingue declarado para en, de, fr, it, pt, hi, es y th.
- Inferencia en NPU Tenstorrent Tensix (Wormhole, Blackhole) mediante ttnn.
- Ejecucion tambien en transformers con dtype bfloat16 y device_map automatico.
- No incluye tool calling, modo thinking ni capacidades de vision o audio en la informacion disponible.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: ejecutar un Llama 3.1 8B en Wormhole o Blackhole con 6,967 GB de pesos empaquetados en lugar de 16,06 GB en bf16, liberando DRAM para el KV cache y lotes mayores.
- Servicio de continuacion de texto en produccion: al ser un modelo preentrenado, encaja en tareas de autocompletado, generacion de resumenes por prefijo y completado de documentos donde no se requiere formato conversacional.
- Prototipado de pipelines de inferencia en hardware no GPU: validar latencia y throughput en NPU antes de migrar cargas desde A100 o H100, usando la misma API ttnn.
- Investigacion sobre cuantizacion block floating point: comparar la degradacion (KL 0,03860) frente a bf16 y Q4_K_M en tareas de evaluacion controladas.
- Generacion multilingue en ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes, aprovechando la cobertura idiomatica declarada.
- Verificacion de integridad de pesos: usar verify_grid.py y pack_tensix.py para auditar el empaquetado antes de desplegar en flotas de NPU.
- Educacion y experimentacion: reproducir el flujo de cuantizacion GPTQ a formatos Tensix sobre un modelo abierto y ampliamente documentado.

## Benchmarks y rendimiento

| Metrica | bfp4 (este repo) | bfp8 | BF16 (referencia) | Q4_K_M (llama.cpp) |
|---|---|---|---|---|
| Tamano empaquetado (GB) | 6,967 | 9,517 | 16,06 | 4,921 |
| KL medio a BF16 | 0,03860 | 0,00095 | 0 | 0,03478 |

La medicion de KL cubre 8.184 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano, con un limite de KL medio de 1,5 veces la referencia Q4_K_M. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/DRAM estimada: 6,967 GB para la variante bfp4 empaquetada; 9,517 GB para bfp8; 16,06 GB para bf16.
- Hardware objetivo: NPU Tenstorrent Tensix (Wormhole, Blackhole) mediante tt-metal y ttnn.
- GPU: no es el destino principal; puede cargarse en GPU con transformers en bfloat16, requiriendo del orden de 16 GB mas overhead de activaciones y KV cache.
- Cabe en GPU de consumo con 24 GB (RTX 3090, RTX 4090) en bf16; la variante empaquetada esta pensada para NPU, no para CUDA.
- Opciones de despliegue: ttnn/tt-metal (nativo), transformers con device_map auto, scripts pack_tensix.py y verify_grid.py para empaquetado y verificacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-Tensix-BFP4-Down8 | 8,03 B | heredado del base | safetensors Tensix (bfp4/bfp8) | Llama 3.1 | Hugging Face, 157 descargas |
| meta-llama/Llama-3.1-8B | 8,03 B | 128.000 tokens | safetensors bf16 | Llama 3.1 | Hugging Face, ampliamente usado |
| Q4_K_M de Llama-3.1-8B (llama.cpp) | 8,03 B | heredado del base | GGUF | Llama 3.1 | ampliamente disponible |
| unsloth/Llama-3.1-8B | 8,03 B | heredado del base | safetensors bf16 | Llama 3.1 | Hugging Face |

La diferencia clave frente a las alternativas es el formato de pesos orientado a NPU Tensix y el perfil de precision mixta (4/8 bits), que no tiene equivalente directo en el ecosistema GGUF o CUDA.

## Limitaciones y advertencias

- Modelo preentrenado sin plantilla de chat: no responde como asistente conversacional sin adaptacion adicional.
- Degradacion de calidad medible: KL medio de 0,03860 frente a bf16, superior al 0,03478 de Q4_K_M y muy por encima del 0,00095 de bfp8.
- La evaluacion de KL se limita a 8.184 posiciones de ingles y coreano; no cubre el resto de idiomas declarados ni tareas de razonamiento o codigo.
- Dependencia de hardware y software especificos: el empaquetado nativo requiere tt-metal/ttnn y NPU Tensix; fuera de ese entorno se pierde la ventaja de memoria.
- Licencia Llama 3.1 Community License con Acceptable Use Policy: revisar restricciones antes de uso comercial y obligaciones de atribucion ("Built with Llama").
- Riesgo de alucinacion inherente al modelo base, no mitigado por la cuantizacion.
- Sesgos heredados de los datos de entrenamiento de Llama 3.1, no evaluados en esta ficha.
- El repositorio tiene 157 descargas y 0 likes: ecosistema pequeno, menor soporte comunitario y menos validacion independiente.
- Los scripts pack_tensix.py y verify_grid.py tienen licencia Apache-2.0, distinta de la de los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Tensix-BFP4-Down8
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Referencia bf16 usada en la comparativa: https://huggingface.co/unsloth/Llama-3.1-8B/tree/3f0d51f8e5640f98f1a96ea9044a0e55c0a83814
- Licencia: https://huggingface.co/Xylolabs/Llama-3.1-8B-Tenstorrent-Tensix/blob/main/LICENSE
