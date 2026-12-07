# Synapsr/troer-pro-v1

## Resumen
Troer Pro v1 es un adaptador PEFT (QLoRA) sobre el modelo base `google/madlad400-3b-mt`, un transformer encoder-decoder de 3B parámetros, especializado en traducción automática entre bretón (en sus variantes peurunvan, KLT oral y gwenedeg/vannetais), galó y francés. Lo desarrolla Synapsr dentro de su familia "Troer" (palabra bretona para "traductor") y se publica con licencia Apache 2.0, lo que lo hace apto para uso comercial sin restricciones adicionales.

El modelo resuelve un problema muy concreto: la traducción de lenguas celtas minoritarias y de variedades dialectales del bretón que los sistemas comerciales (Google Translate, DeepL) no cubren o cubren mal, y donde los modelos multilingües abiertos como MADLAD-400 base rinden muy por debajo de lo aceptable. Según la model card, el adaptador aporta una mejora de +22,57 chrF++ sobre el modelo base en la suite BrezhBench v1.

El paquete pesa aproximadamente 0,4 GB (adaptador de 180 MB) y se distribuye en formato `peft-seq2seq`, por lo que requiere cargar el modelo base MADLAD-400 3B junto con el adaptador. La ventana de contexto, el número exacto de tokens de entrenamiento y la composición del dataset no se detallan en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MADLAD-400 3B T5 encoder-decoder + QLoRA (rank 32, alpha 64) |
| Parámetros totales | 3B (modelo base); 94,4M parámetros entrenables en el adaptador |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible explícitamente; la model card menciona inferencia en NF4 (<4 GB VRAM) |
| Idiomas soportados | bretón (peurunvan, KLT oral, gwenedeg/vannetais), galó, francés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT, `peft-seq2seq`) |

## Arquitectura y entrenamiento
El modelo es un adaptador QLoRA (rank 32, alpha 64) aplicado sobre todas las proyecciones de atención y feed-forward del encoder-decoder T5 de MADLAD-400 3B (q, k, v, o, wi_0, wi_1, wo), con 94,4 millones de parámetros entrenables. Según la model card, el entrenamiento se organizó en dos etapas: una primera fase general y una "Stage 2 Pure Human Gold", seguida de un proceso de "LoRA Soup" (mezcla de adaptadores). No se especifica el número de tokens de entrenamiento ni la composición exacta del dataset más allá de la mención a datos humanos de alta calidad en la segunda etapa.

La innovación principal no es arquitectónica sino de especialización: el adaptador concentra la capacidad del modelo base en un par de lenguas de bajos recursos, logrando que un modelo de 3B supere a sistemas comerciales en bretón estándar y cubra galó, que ni Google Translate ni DeepL soportan. La model card también lo posiciona como componente del ensemble "Troer Max v4 Peak" junto a adaptadores de otras familias T5.

## Capacidades
- Traducción bidireccional bretón-francés y galó-francés.
- Cobertura de variantes dialectales del bretón: peurunvan (estándar), KLT oral (radio) y gwenedeg/vannetais.
- Fidelidad gramatical simbólica alta (99,19% según la model card), con especial atención a mutaciones consonánticas y sintaxis bretona.
- Manejo de terminología y topónimos (chrF++ de 60,45 en ese track).
- Traducción sin glosario ni base de conocimiento externa (standalone).
- No se documentan capacidades de tool calling, agentes, visión ni audio.

## Casos de uso
- Traducción de documentación administrativa y pública al bretón: el adaptador permite traducir textos institucionales francés-bretón con fidelidad gramatical alta, útil para oficinas públicas de Bretaña que necesitan cumplir con la cooficialidad lingüística.
- Localización de medios de comunicación y radio: el track de bretón oral (KLT) está específicamente cubierto, lo que permite subtitular o transcribir contenido radiofónico con un chrF++ de 32,97 en ese registro.
- Traducción de contenido editorial y literario hacia galó: al ser uno de los pocos sistemas que cubre galó (chrF++ 36,17), sirve para proyectos de revitalización lingüística de Haute-Bretagne.
- Preservación y digitalización de patrimonio oral: transcripción y traducción de grabaciones en gwenedeg, una variante con pocos recursos y escasa cobertura en herramientas comerciales.
- Integración en CMS o webs municipales: al pesar 180 MB el adaptador y requerir menos de 4 GB de VRAM en NF4, puede desplegarse en infraestructura modesta para traducción automática de contenidos web institucionales.
- Investigación en lingüística computacional de lenguas celtas: sirve como baseline reproducible y con licencia permisiva para experimentos de traducción de bajos recursos, con la suite BrezhBench v1 como referencia.
- Traducción de señalética y material turístico: la cobertura de topónimos (chrF++ 60,45) lo hace adecuado para traducir nombres de lugares y términos geográficos bretones.

## Benchmarks y rendimiento
Resultados declarados por el autor (no verificados) en la suite BrezhBench v1 (48 ítems, 6 tracks):

| Métrica | Valor |
|---|---|
| chrF++ global (6 tracks, 48 ítems) | 49,30 |
| BLEU global | 26,81 |
| Fidelidad gramatical simbólica | 99,19% |
| chrF++ solo bretón (40 ítems) | 51,69 |
| chrF++ peurunvan (estándar) | 63,60 |
| chrF++ mutaciones y sintaxis | 75,01 |
| chrF++ radio oral / KLT | 32,97 |
| chrF++ gwenedeg (vannetais) | 29,39 |
| chrF++ terminología y topónimos | 60,45 |
| chrF++ galó | 36,17 |

Comparativa en la misma suite (según la model card):

| Solución | chrF++ global (48) | Bretón (40) | BR→FR | FR→BR | Galó |
|---|---:|---:|---:|---:|---:|
| Troer Max v4 Peak (12B) | 63,73 | 68,74 | 72,4 | 67,1 | 36,4 |
| Portail OPAB (2026) | 54,29 | 62,11 | 54,8 | 65,4 | N/A |
| Google Translate | 50,09 | 57,30 | 45,7 | 62,4 | N/A |
| Troer Pro v1 (3B) | 49,30 | 51,69 | 46,1 | 54,1 | 36,2 |
| Troer Mini v2 (484M) | 48,44 | 52,46 | 67,4 | 45,7 | 26,5 |
| lgrobol M2M-100 418M | 30,08 | 31,61 | 69,6 | — | N/A |
| TranslateGemma-12B base | 30,02 | 30,31 | 32,6 | 29,3 | 28,4 |
| Google MADLAD-400 3B base | 26,73 | 26,65 | 29,7 | 25,2 | N/A |
| Apertium | 12,63 | 14,71 | 39,6 | — | N/A |

En el conjunto externo Tatoeba-Challenge bre-fra (120 pares bidireccionales), la model card declara 48,10 chrF++ global y 58,70 en BR→FR.

## Requisitos de hardware
- VRAM estimada: menos de 4 GB en cuantización NF4 según la model card; en fp16 el modelo base de 3B requiere aproximadamente 6-7 GB.
- GPU recomendadas: cualquier GPU consumer con 8 GB o más (RTX 3060, 3070, 4060, 4070) para fp16; A100/H100 no son necesarias para este tamaño.
- Cabe en GPU consumer: sí, incluso en configuraciones de 6-8 GB con cuantización.
- Opciones de despliegue: al ser un adaptador PEFT sobre T5, se puede servir con la librería `transformers` + `peft`, y potencialmente con TGI o vLLM si soportan el modelo base MADLAD-400; llama.cpp/Ollama requerirían conversión a GGUF, no documentada.
- Latencia: aproximadamente 0,32 s por frase en GPU según la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | chrF++ global (BrezhBench v1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Troer Pro v1 | 3B (+ adaptador 94,4M) | no disponible | 49,30 | Apache 2.0 | Hugging Face |
| Google MADLAD-400 3B base | 3B | no disponible | 26,73 | Apache 2.0 | Hugging Face |
| Troer Mini v2 | 484M | no disponible | 48,44 | MIT | Hugging Face |
| lgrobol M2M-100 418M | 418M | no disponible | 30,08 | no disponible | Hugging Face |
| Google Translate | propietario | no disponible | 50,09 | propietario | API comercial |

Troer Pro v1 ofrece el mejor equilibrio entre licencia permisiva y cobertura de galó entre los modelos abiertos de su tamaño, aunque queda por debajo de Google Translate en chrF++ global (49,30 frente a 50,09) y muy por debajo de Troer Max v4 (63,73), que requiere 12B.

## Limitaciones y advertencias
- Los benchmarks son declarados por el autor y no están verificados (`verified: false`); deben tomarse con cautela.
- Rendimiento notablemente inferior en gwenedeg (29,39 chrF++) y en bretón oral de radio (32,97), lo que limita su uso en esos registros sin revisión humana.
- El galó alcanza solo 36,17 chrF++, un nivel bajo para producción sin postedición.
- No se documentan sesgos específicos, pero al entrenarse sobre datos humanos de bretón y francés puede heredar sesgos de esas fuentes.
- Riesgo de alucinación en terminología especializada no cubierta por el entrenamiento.
- Requiere cargar el modelo base MADLAD-400 3B además del adaptador, lo que multiplica los requisitos de memoria frente al tamaño del paquete (0,4 GB).
- No se especifican la longitud de contexto ni el volumen de datos de entrenamiento, lo que dificulta evaluar su robustez en textos largos.
- La licencia Apache 2.0 permite uso comercial, pero la model card no ofrece garantías sobre calidad en dominios no evaluados.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Synapsr/troer-pro-v1
- Modelo base: https://huggingface.co/google/madlad400-3b-mt
- Perfil del autor: https://huggingface.co/Synapsr
- Repositorio de evaluación (referenciado en la model card): `eval/benchmark_competitors_48.json` dentro del repo del modelo
- Portal OPAB (referencia comparativa): https://niverel.brezhoneg.bzh
