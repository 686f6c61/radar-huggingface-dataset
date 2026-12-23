# nicktitterton/latent-tuner-v3

## Resumen
Latent Tuner v3 es un sistema de embeddings musicales multimodales de 256 dimensiones desarrollado por Nick Titterton, publicado bajo licencia MIT en Hugging Face. No es un modelo generativo de lenguaje, sino un modelo de recuperación y recomendación musical: proyecta canciones en una hiperesfera unitaria S^255 para permitir navegación geométrica en el espacio latente (vecinos más cercanos por coseno, interpolación geodésica con slerp, aritmética vectorial y direccionamiento por ejes de género o acústica).

El paquete incluye 26.000 pistas de YouTube Music con embeddings precalculados, metadatos, coordenadas t-SNE 2D, ejes de dirección calibrados y los pesos de un modelo PyTorch de dos torres con LightGCN. Está pensado para desarrolladores que quieran construir sistemas de descubrimiento musical, recomendación o exploración interactiva sin entrenar desde cero.

Su relevancia radica en la combinación de audio dual (MIT/AST y LAION-CLAP), texto semántico (BGE-small) y grafo de co-ocurrencia de playlists, con una evaluación de fuga cero publicada y métricas de calibración de dirección. El repositorio pesa 0,2 GB y no tiene descargas ni likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos torres (Song Tower: MLP residual multimodal + LightGCN de 2 capas; User Tower: atención de gusto con 4 cabezas) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; modelo de embeddings) |
| Tipos de cuantizacion | Float32 y Int8 por vector con escala (error coseno medio 0,000024) |
| Idiomas soportados | no disponible (texto de metadatos en inglés) |
| Licencia | MIT |
| Formato de pesos | PyTorch state dict (`model_v3.pt`), NumPy `.npy`, binario Int8 propio (`embeddings.i8`), JSON |

## Arquitectura y entrenamiento
El modelo `V3GraphMultimodalEmbedder` consta de dos torres. La Song Tower es un MLP residual multimodal con dropout de modalidad (35% artist-ID, 55% track-residual, 15% audio) seguido de propagación LightGCN de 2 capas con pesos aprendidos (self=0,265; 1-hop=0,620; 2-hop=0,114). La User Tower usa atención de gusto con 4 cabezas. La dimensión oculta es 768 y la dimensión de salida 256.

El catálogo parte de 44.151 pistas verificadas de YouTube Music (16.243 artistas, 606 playlists comunitarias, 413.569 aristas de co-ocurrencia), exportando las 26.000 principales. Los usuarios de entrenamiento son 39.906: 37.455 oyentes reales de ListenBrainz 2026 (88,5 millones de escuchas, 212.487 coincidencias exactas), 1.844 usuarios de HetRec Last.fm 2K y 606 curadores de YouTube Music. Las entradas multimodales incluyen audio dual en 14.793 pistas (56,9% del catálogo) con MIT/AST (768-D) y LAION-CLAP (512-D), más embeddings de texto BGE-small-en-v1.5 (384-D) en todas las pistas.

El entrenamiento combina InfoNCE con 4.096 negativos duros, InfoNCE de co-ocurrencia canción-canción, alineación de etiquetas, destilación de audio y pérdida de uniformidad hiperesférica. La geometría resultante tiene rango efectivo 74,61 y coseno medio por pares de 0,0769.

## Capacidades
- Generación de embeddings musicales de 256 dimensiones normalizados en la hiperesfera unitaria.
- Recuperación por vecino más cercano coseno sobre 26.000 pistas.
- Interpolación geodésica (slerp) y aritmética vectorial entre canciones.
- Direccionamiento calibrado por género (pureza@10 del 80-100% con slerp al 70%).
- Direccionamiento acústico mediante ejes AudioSet-527 (AUC en sondas retenidas de 0,971-0,998 en 8 ejes).
- Representación de usuarios mediante vectores de gusto (14 arquetipos de oyente 2026 incluidos).
- Cuantización Int8 compacta con error coseno de 0,000024.
- No dispone de generación de texto, tool calling, agentes ni capacidades multilingües.

## Casos de uso
- Descubrimiento musical por similitud: dado un `videoId`, calcular el producto escalar contra la matriz `(26000, 256)` y devolver los k vecinos más cercanos por coseno; adecuado porque los vectores ya están normalizados y la búsqueda es una operación matricial directa.
- Recomendación personalizada de dos torres: usar la User Tower con atención de gusto para generar un vector de usuario a partir de su historial y recuperar canciones por similitud; el modelo fue entrenado con 39.906 usuarios reales y negativos duros.
- Exploración interactiva en mapa 2D: emplear `coords_2d.npy` (t-SNE coseno precalculado) para renderizar un mapa navegable de las 26.000 pistas en una interfaz web.
- Direccionamiento por género o acústica: aplicar slerp hacia los centroides de `space.json` para generar playlists con pureza de género del 80-100% o perfiles acústicos como "Warm & Acoustic".
- Sistemas de arranque en frío: usar los embeddings de texto BGE-small y los ejes acústicos para recomendar pistas sin historial de interacciones, aprovechando la alineación multimodal del entrenamiento.
- Análisis de catálogo y clustering: los 16 clusters etiquetados y las 20 componentes PCA principales de `space.json` permiten segmentar catálogos musicales o detectar nichos.
- Integración en pipelines de recomendación existentes: el state dict de PyTorch y el formato Int8 permiten servir el modelo en producción con baja huella de memoria (6,4 MB para los embeddings cuantizados).

## Benchmarks y rendimiento

Ablación controlada de 4 variantes sobre 550 usuarios agrupados por artista (cohorte 2026, particiones congeladas sin fuga):

| Variante | Recall@20 | Recall@50 | NDCG@20 | MRR |
|---|---:|---:|---:|---:|
| `textBgeOnly` | 6,16% | 7,82% | 0,0606 | 0,0809 |
| `dualAudioOnly` | 1,27% | 2,06% | 0,0156 | 0,0271 |
| `A_v2_baseline` (28 épocas) | 14,64% | 22,17% | 0,1367 | 0,1725 |
| `B_dual_audio_AST` (+MIT-AST) | 15,28% | 22,00% | 0,1423 | 0,1801 |
| `C_hard_neg_4096` (+4.096 negativos duros) | 26,15% | 37,96% | 0,2474 | 0,3569 |
| `D_full_v3_LightGCN` (75 épocas, publicado) | 27,76% | 37,30% | 0,2704 | 0,3804 |

Calibración de dirección: pureza@10 del 80-100% con slerp geodésico al 70% en 8 géneros (breakcore, ambient, shoegaze, metal, hiphop, jazz_soul, classical, folk). Ejes acústicos AudioSet-527 con AUC de 0,971-0,998 en 8 ejes.

## Requisitos de hardware
- Inferencia de embeddings: la matriz completa Float32 ocupa 25,4 MB; la versión Int8 ocupa 6,4 MB. Cabe en CPU y en cualquier GPU consumer.
- Pesos del modelo: `model_v3.pt` ocupa 164,1 MB; requiere GPU con al menos 1-2 GB de VRAM para cargar el state dict completo.
- GPU recomendadas: no se especifican; cualquier GPU con soporte PyTorch (RTX 3060 o superior) es suficiente para el tamaño del modelo.
- Despliegue: PyTorch nativo; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles. La búsqueda por coseno sobre 26.000 vectores de 256 dimensiones es una operación matricial de bajo coste.

## Comparativa con modelos similares
No se han proporcionado modelos comparables en la información disponible. Como referencia de categoría, los sistemas de embeddings musicales como CLAP (LAION) o MERT operan en espacios latentes de audio, pero no se dispone de datos comparativos directos en esta ficha.

## Limitaciones y advertencias
- El catálogo está limitado a 26.000 pistas de YouTube Music; canciones fuera del catálogo no tienen embedding precalculado.
- El 43,1% del catálogo (11.207 pistas) no tiene audio directo y depende solo de texto y grafo.
- El texto de metadatos y los embeddings BGE-small están en inglés; el soporte multilingüe no está documentado.
- Los indicadores de biblioteca personal (inLibrary, isLiked, homeVector, tasteFacets, importedPlaylists) fueron eliminados de la release pública, por lo que no se puede reproducir la personalización original.
- La evaluación se realizó sobre usuarios de ListenBrainz y Last.fm; el rendimiento en otros dominios o catálogos no está validado.
- Licencia MIT permite uso comercial sin restricciones, pero no hay garantías de precisión ni soporte.
- El modelo no genera texto ni mantiene conversaciones; no debe usarse para tareas fuera de recuperación y representación musical.

## Enlaces
- Hugging Face: https://huggingface.co/nicktitterton/latent-tuner-v3
- Demo: https://latent-tuner.nicktitterton.com
- GitHub: https://github.com/NTitterton/latent-tuner
